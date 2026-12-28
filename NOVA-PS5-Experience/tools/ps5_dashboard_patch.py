#!/usr/bin/env python3
"""Apply the NOVA 5 PS5-style dashboard to the restored C source.

The v4 game scanner, PKG metadata reader, profile storage, and launch code are
left intact. This patch replaces only the presentation layer and a few
controller-routing branches.
"""
from pathlib import Path
import re

SOURCE = Path("src/main.c")
if not SOURCE.exists():
    raise SystemExit("src/main.c was not restored before the PS5 dashboard patch.")

source = SOURCE.read_text(encoding="utf-8")


def replace_function(text: str, name: str, replacement: str) -> str:
    pattern = re.compile(
        rf"(?ms)^static\b[^;]*?\b{re.escape(name)}\s*\([^;]*?\)\s*\{{"
    )
    match = pattern.search(text)
    if not match:
        raise SystemExit(f"Could not find function body: {name}")

    start = match.start()
    opening = text.find("{", match.start())
    depth = 0
    state = "code"
    escaped = False
    i = opening

    while i < len(text):
        char = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""

        if state == "line_comment":
            if char == "\n":
                state = "code"
        elif state == "block_comment":
            if char == "*" and nxt == "/":
                state = "code"
                i += 1
        elif state == "string":
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                state = "code"
        elif state == "char":
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "'":
                state = "code"
        else:
            if char == "/" and nxt == "/":
                state = "line_comment"
                i += 1
            elif char == "/" and nxt == "*":
                state = "block_comment"
                i += 1
            elif char == '"':
                state = "string"
            elif char == "'":
                state = "char"
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    end = i + 1
                    return text[:start] + replacement.strip() + text[end:]
        i += 1

    raise SystemExit(f"Unbalanced function body: {name}")


def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one {label} block, found {count}.")
    return text.replace(old, new, 1)


source = replace_function(source, "background", r'''
static void background(int frame) {
    gradient_rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT,
                  (Color){12, 19, 39}, (Color){4, 7, 17});
    rect(0, 0, SCREEN_WIDTH, 1, C_BORDER);
    rect(0, 146, SCREEN_WIDTH, 1, mix(C_BG0, C_BORDER, 1, 3));
    if (motion_enabled) {
        int drift = (frame / 7) % 100;
        int pulse = (frame / 5) % 12;
        ring(1510 + drift, 520, 230 + pulse, 2,
             mix(C_BG0, C_BORDER, 1, 5));
        ring(1510 + drift, 520, 310 + pulse, 1,
             mix(C_BG0, C_BORDER, 1, 7));
        rect(0, 990, SCREEN_WIDTH, 90,
             mix(C_BG0, C_BG2, 1, 5));
    } else {
        rect(0, 990, SCREEN_WIDTH, 90, C_BG0);
    }
}
''')

source = replace_function(source, "header", r'''
static void header(int page) {
    char avatar[2] = { profile_name[0] ? (char)toupper((unsigned char)profile_name[0]) : 'N', '\0' };
    char clock_line[48];
    format_local_clock(clock_line, sizeof(clock_line));

    text("NOVA", 76, 48, 4, C_WHITE);
    text("HOME EXPERIENCE", 79, 94, 1, C_MUTED);

    text("JOGOS", 340, 67, 2,
         page == PAGE_HOME ? C_WHITE : C_MUTED);
    text("BIBLIOTECA", 470, 67, 2,
         page == PAGE_LIBRARY ? C_WHITE : C_MUTED);
    if (page == PAGE_HOME) rect(338, 102, 82, 4, C_CYAN);
    else if (page == PAGE_LIBRARY) rect(468, 102, 144, 4, C_CYAN);

    if (page == PAGE_SETTINGS) {
        text("CONFIGURACOES", 730, 67, 1, C_CYAN);
    } else if (page == PAGE_ASSISTANT) {
        text("AJUDA", 730, 67, 1, C_CYAN);
    }

    text(clock_line, 1290, 47, 1, C_MUTED);
    ring(1660, 72, 25, 3, C_BORDER);
    text(avatar, 1651, 58, 2, C_WHITE);
    text_limited(profile_name[0] ? profile_name : "JOGADOR",
                 1700, 63, 1, 20, C_WHITE);
    text("OPTIONS  CONTROLE", 1700, 97, 1, C_CYAN);
}
''')

source = replace_function(source, "footer", r'''
static void footer(const char *hint) {
    rect(72, 1010, 1776, 1, mix(C_BG0, C_BORDER, 1, 3));
    text_limited(hint, 82, 1034, 1, 142, C_MUTED);
    text("NOVA 5.0  |  HOME EXPERIENCE", 1580, 1034, 1, C_MUTED);
}
''')

source = replace_function(source, "home_page", r'''
static void home_page(int selected, int frame) {
    int total = installed_game_count + 1; /* last tile opens the full library */
    if (total < 1) total = 1;
    if (selected < 0) selected = 0;
    if (selected >= total) selected = total - 1;

    const int tile_w = 176;
    const int tile_h = 176;
    const int gap = 28;
    int visible = total < 6 ? total : 6;
    int first = selected - visible / 2;
    if (first < 0) first = 0;
    if (first + visible > total) first = total - visible;
    int row_w = visible * tile_w + (visible - 1) * gap;
    int x0 = (SCREEN_WIDTH - row_w) / 2;
    int y0 = 292;

    char clock_line[48], count_line[80];
    format_local_clock(clock_line, sizeof(clock_line));
    snprintf(count_line, sizeof(count_line), "%d TITULOS  |  %d FAVORITOS",
             installed_game_count, favorite_count);

    text("RECENTES", 80, 205, 2, C_WHITE);
    text(count_line, 1540, 207, 1, C_MUTED);

    for (int slot = 0; slot < visible; ++slot) {
        int idx = first + slot;
        int x = x0 + slot * (tile_w + gap);
        int is_selected = idx == selected;

        if (idx < installed_game_count) {
            GameInfo *game = &installed_games[idx];
            draw_game_cover(idx, x, y0, tile_w, tile_h,
                            idx + 1, is_selected, frame);
            text_limited(game->title, x, y0 + tile_h + 30, 1, 23,
                         is_selected ? C_WHITE : C_MUTED);
        } else {
            rect(x, y0, tile_w, tile_h, C_PANEL);
            gradient_rect(x + 2, y0 + 2, tile_w - 4, tile_h - 4,
                          C_PANEL2, C_BG2);
            outline(x, y0, tile_w, tile_h, is_selected ? 3 : 1,
                    is_selected ? C_CYAN : C_BORDER);
            for (int gy = 0; gy < 2; ++gy) {
                for (int gx = 0; gx < 2; ++gx) {
                    rect(x + 48 + gx * 42, y0 + 42 + gy * 42,
                         30, 30, (gx + gy) % 2 ? C_CYAN : C_WHITE);
                }
            }
            text("LIB", x + 66, y0 + 137, 1, C_WHITE);
            text("BIBLIOTECA", x + 10, y0 + tile_h + 30, 1,
                 is_selected ? C_WHITE : C_MUTED);
        }

        if (idx < installed_game_count &&
            is_favorite(installed_games[idx].title_id)) {
            text("*", x + tile_w - 20, y0 + tile_h + 30, 2, C_GOLD);
        }
    }

    GameInfo *featured = selected_game(PAGE_HOME, selected);
    if (featured) {
        int type_is_game = is_game_category(featured->category);
        text("SELECIONADO", 86, 620, 1, C_CYAN);
        text_limited(featured->title, 82, 675, 4, 36, C_WHITE);
        text(featured->title_id, 86, 728, 1, C_MUTED);
        text(type_is_game ? "JOGO INSTALADO" : "APLICATIVO INSTALADO",
             86, 758, 1, C_MUTED);

        rect(82, 797, 250, 64, C_WHITE);
        text("X  INICIAR", 118, 819, 2, C_BG0);
        text("QUADRADO  FAVORITO", 365, 824, 1, C_WHITE);
        text(is_favorite(featured->title_id) ? "SALVO NOS FAVORITOS" :
             "ADICIONAR AOS FAVORITOS", 365, 854, 1, C_MUTED);

        draw_game_cover(selected, 1245, 600, 500, 281,
                        selected + 1, 0, frame);
    } else {
        text("BIBLIOTECA DE JOGOS", 86, 622, 3, C_WHITE);
        if (installed_game_count > 0) {
            text("Explore todos os jogos e aplicativos instalados no console.",
                 88, 682, 2, C_MUTED);
        } else {
            text("Nenhum titulo foi encontrado nesta varredura.",
                 88, 682, 2, C_MUTED);
            char diag[112];
            snprintf(diag, sizeof(diag), "%d RAIZES ABERTAS  |  %d PASTAS  |  %d APP.PKG",
                     scan_roots_opened, scan_folders_seen, scan_pkg_files_found);
            text(diag, 88, 730, 1, C_GOLD);
        }
        rect(82, 797, 300, 64, C_CYAN_DARK);
        text("X  ABRIR BIBLIOTECA", 108, 819, 1, C_WHITE);
    }

    text("DIRECIONAL  NAVEGAR   X  ABRIR / JOGAR   L1/R1  ALTERNAR ABA",
         84, 947, 1, C_MUTED);
    text("OPTIONS  CENTRO DE CONTROLE   L2  PESQUISAR",
         84, 975, 1, C_MUTED);
    footer("X  ABRIR     QUADRADO  FAVORITO     OPTIONS  CENTRO DE CONTROLE");
}
''')

source = replace_function(source, "quick_panel", r'''
static void quick_panel(int selected) {
    const char *labels[6] = {
        "ATUALIZAR BIBLIOTECA", "FAVORITOS", "MOVIMENTO",
        "APARENCIA", "PERFIL LOCAL", "CONFIGURACOES"
    };
    const char *states[6] = {
        "RELER OS ARMAZENAMENTOS", favorites_only ? "SOMENTE FAVORITOS" : "TODOS OS TITULOS",
        motion_enabled ? "ANIMACOES ATIVADAS" : "ANIMACOES REDUZIDAS",
        "TROCAR TEMA DO NOVA", profile_name[0] ? profile_name : "JOGADOR",
        "ABRIR AJUSTES DO AMBIENTE"
    };

    rect(142, 690, 1636, 270, C_BG2);
    outline(142, 690, 1636, 270, 2, C_BORDER);
    text("CENTRO DE CONTROLE", 184, 724, 2, C_WHITE);
    text("ATALHOS RAPIDOS DO NOVA", 187, 752, 1, C_MUTED);

    const int x0 = 178, y = 782, w = 245, h = 128, gap = 16;
    for (int i = 0; i < 6; ++i) {
        int x = x0 + i * (w + gap);
        rect(x, y, w, h, i == selected ? C_PANEL2 : C_PANEL);
        outline(x, y, w, h, i == selected ? 3 : 1,
                i == selected ? C_CYAN : C_BORDER);
        ring(x + 28, y + 30, 13, 2, i == selected ? C_CYAN : C_MUTED);
        text_limited(labels[i], x + 54, y + 18, 1, 23, C_WHITE);
        text_limited(states[i], x + 20, y + 77, 1, 32, C_MUTED);
    }
    text("DIRECIONAL  ESCOLHER     X  EXECUTAR     O / OPTIONS  FECHAR",
         184, 936, 1, C_CYAN);
}
''')

source = replace_function(source, "selected_game", r'''
static GameInfo *selected_game(int page, int selected) {
    if (page == PAGE_LIBRARY) {
        if (selected < 0 || selected >= visible_game_count) return NULL;
        return &installed_games[visible_games[selected]];
    }
    if (page == PAGE_HOME) {
        if (selected < 0 || selected >= installed_game_count) return NULL;
        return &installed_games[selected];
    }
    return NULL;
}
''')

source = replace_once(
    source,
    'if (pressed & ORBIS_PAD_BUTTON_L1) { page = (page + 3) % 4; selected = 0; assistant_answer_open = -1; }\n'
    '            if (pressed & ORBIS_PAD_BUTTON_R1) { page = (page + 1) % 4; selected = 0; assistant_answer_open = -1; }',
    'if (pressed & ORBIS_PAD_BUTTON_L1) { page = (page == PAGE_HOME) ? PAGE_LIBRARY : PAGE_HOME; selected = 0; assistant_answer_open = -1; }\n'
    '            if (pressed & ORBIS_PAD_BUTTON_R1) { page = (page == PAGE_HOME) ? PAGE_LIBRARY : PAGE_HOME; selected = 0; assistant_answer_open = -1; }',
    "L1/R1 tab navigation"
)

source = replace_once(
    source,
    'int count = installed_game_count < 5 ? installed_game_count : 5;',
    'int count = installed_game_count + 1;',
    "home tile selection count"
)

source = replace_once(
    source,
    'else if (quick_selected == 5 && profile_pin_hash) { access_screen = ACCESS_LOGIN; clear_pin_entry(); pin_key_selected = 0; }',
    'else if (quick_selected == 5) { page = PAGE_SETTINGS; selected = 0; assistant_answer_open = -1; }',
    "quick-panel settings route"
)

source = replace_once(
    source,
    'if (pressed & ORBIS_PAD_BUTTON_CROSS) {\n'
    '                if (page == PAGE_HOME || page == PAGE_LIBRARY) detail_open = 1;\n'
    '                else if (page == PAGE_ASSISTANT) assistant_answer_open = selected;\n'
    '            }',
    'if (pressed & ORBIS_PAD_BUTTON_CROSS) {\n'
    '                if (page == PAGE_HOME && selected == installed_game_count) {\n'
    '                    page = PAGE_LIBRARY; selected = 0; favorites_only = 0; category_filter = 0;\n'
    '                    refresh_visible_games(); detail_open = 0;\n'
    '                } else if (page == PAGE_HOME || page == PAGE_LIBRARY) detail_open = 1;\n'
    '                else if (page == PAGE_ASSISTANT) assistant_answer_open = selected;\n'
    '            }',
    "home library-tile action"
)

if "static int static char search_query[32]" in source:
    raise SystemExit("Broken search_query declaration remains.")
if "draw_game_cover(selected, 1245, 600, 500, 281" not in source:
    raise SystemExit("PS5-style home hero was not inserted.")
if "page = PAGE_SETTINGS; selected = 0;" not in source:
    raise SystemExit("Control Center settings action was not inserted.")

SOURCE.write_text(source, encoding="utf-8")
print("NOVA 5 dashboard patch applied: full-width home, horizontal game rail, selected-game hero, and bottom Control Center.")
