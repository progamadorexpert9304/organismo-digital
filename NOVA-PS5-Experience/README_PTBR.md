# NOVA — Home Experience 4.0 para PS4

O **NOVA 4.0** é um ambiente homebrew independente, inspirado na organização visual do PS5. Ele roda como aplicativo PKG no PS4; não substitui o sistema operacional nem o shell nativo. A interface usa elementos originais NOVA, não arquivos de sistema ou recursos proprietários da Sony.

## O foco desta versão

- **Hub inicial NOVA:** painel com jogo em destaque, perfil local, relógio, armazenamento da partição `/user`, contagem da biblioteca e estado da varredura.
- **Biblioteca com leitura de PKG:** além de `param.sfo` solto e metadados em appmeta, lê a entrada `PARAM.SFO` (ID `0x1000`) na tabela clara dos `app.pkg` instalados. Isso ajuda especialmente instalações em armazenamento estendido sem `appmeta/param.sfo`.
- **Capas dentro do PKG:** quando não existe `icon0.png` numa pasta acessível, tenta ler a entrada clara `icon0.png` (ID `0x1200`) do `app.pkg` e desenha uma miniatura local.
- **Diagnóstico de descoberta:** mostra raízes acessíveis, pastas vistas, arquivos `app.pkg`, SFOs recuperados do PKG, pacotes sem SFO válido e limite da biblioteca.
- **Central de Controle NOVA:** acesso rápido para atualizar biblioteca, alternar favoritos, movimento/animações, aparência, editar perfil local e bloquear a sessão.
- **Perfis locais:** nome, PIN de conveniência, tema, movimento e favoritos ficam no armazenamento local do NOVA.
- **Tipografia e movimento:** fonte Inter rasterizada com FreeType, antialias, cartões animados e transições entre telas.

## O que a leitura de PKG faz — e não faz

O NOVA lê somente entradas pequenas e não criptografadas da tabela CNT do `app.pkg`, como `PARAM.SFO` e `icon0.png`. Não descriptografa PFS, não extrai arquivos de jogos, não instala, não altera nem monta jogos. O executável continua pedindo ao sistema do PS4 para iniciar o Title ID.

A descoberta depende de os diretórios e arquivos estarem montados e legíveis para o processo do homebrew. Se o GoldHEN não expuser a unidade, se o pacote estiver num caminho não coberto, ou se o firmware negar acesso, a biblioteca ainda pode não vê-lo. O diagnóstico agora ajuda a diferenciar uma raiz inacessível de um pacote que foi encontrado mas não continha SFO legível.

## Recursos inspirados no PS5 que são locais ao NOVA

- Home Hub com cartões e jogo em destaque.
- Biblioteca, favoritos, detalhes de título e navegação com DualShock 4.
- Central de Controle NOVA com ações rápidas.
- Perfil local com nome e PIN opcional.
- Preferências de aparência, animação e lista de jogos.

**Não é login PSN.** O perfil/PIN são locais ao aplicativo; não peça nem armazene senha, e-mail, código de verificação ou credenciais da PlayStation Network. Um PKG independente não ganha acesso ao login oficial, Store, amigos, troféus, party chat, serviços online ou às telas privilegiadas do sistema. Essas partes continuam pertencendo ao firmware e aos serviços oficiais.

## Controles

- Direcional: navegar.
- L1/R1: mudar de seção.
- X: confirmar, abrir detalhes e solicitar inicialização do título.
- O: voltar/fechar.
- Quadrado: marcar/desmarcar favorito.
- Triângulo: abrir a biblioteca ou alternar favoritos.
- L2 na biblioteca: pesquisar nome/Title ID.
- L3 na biblioteca: alternar todos, jogos e aplicativos.
- Options: abrir a Central de Controle.

## Build e instalação

Com Docker Desktop instalado, execute no PowerShell dentro da pasta do projeto:

```powershell
powershell -ExecutionPolicy Bypass -File .\build.ps1
```

O workflow restaura a fonte versionada, busca a fonte Inter e o decodificador PNG em revisões fixadas, compila com OpenOrbis e executa `PkgTool.Core pkg_validate`.

Arquivo gerado: `IV0000-NOVA00001_00-NOVAPS5EXP000001.pkg`.

Instale com GoldHEN carregado em Debug Settings > Game > Package Installer. Faça o teste sem alterar arquivos do sistema.

## Importante

A compilação e `pkg_validate` não substituem o teste no PS4 Pro com firmware 13.02 e GoldHEN. O NOVA usa serviços do sistema anfitrião para ler o controle, consultar usuário, desenhar a tela e solicitar o início dos aplicativos; por isso é independente como interface, mas não como sistema operacional.
