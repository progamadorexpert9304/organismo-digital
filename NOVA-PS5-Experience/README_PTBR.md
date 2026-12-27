# NOVA — Home Console para PS4

O **NOVA 3.0** é uma central homebrew independente para PS4, criada com OpenOrbis. Esta edição amplia a biblioteca, usa a arte que já está instalada no console, melhora a tipografia com rasterização antialias e adiciona transições e movimento nos cartões.

## O que mudou nesta versão

- **Biblioteca ampliada:** busca até 512 títulos em diretórios de jogos, apps de usuário, metadados de aplicativos, partições de sistema e pontos de montagem USB/EXT conhecidos.
- **Leitura de PARAM.SFO:** identifica título, Title ID e categoria sem depender de uma lista fixa de prefixos como CUSA.
- **Categorias:** filtro para todos, jogos e aplicativos. Componentes de sistema/serviços que não são apps normais são catalogados, mas não são enviados cegamente para a chamada de inicialização.
- **Capas reais locais:** tenta carregar o `icon0.png` instalado em appmeta ou no diretório do aplicativo e cria uma miniatura em memória. Não baixa arte pela internet.
- **Tipografia Inter:** fonte incorporada ao PKG e desenhada com FreeType em escala real, suavização e suporte a acentos latinos. A fonte bitmap antiga só é usada como fallback caso o módulo de fontes não esteja disponível.
- **Animações:** transição lateral entre páginas, movimento sutil de fundo e elevação dos cartões selecionados. Podem ser desativadas em Ajustes.
- **Diagnóstico da biblioteca:** em Ajustes, consulte quantas raízes abriram, quantas pastas foram vistas, quantos SFOs foram aceitos e se o limite da lista foi alcançado.
- **Perfil local, PIN, favoritos e assistente offline** continuam disponíveis.

## Bibliotecas e recursos empacotados

- OpenOrbis SDK, FreeType do sistema e fonte Inter Variable (SIL Open Font License).
- `stb_image` para ler PNGs locais e gerar miniaturas.
- Módulos runtime OpenOrbis necessários para o pacote.

## Controles

- Direcional: navegar.
- L1/R1: mudar de seção.
- X: confirmar, abrir detalhes e solicitar inicialização do título selecionado.
- O: voltar/fechar.
- Quadrado: marcar/desmarcar favorito.
- Triângulo: abrir a biblioteca ou alternar o filtro de favoritos.
- L2 na biblioteca: abrir pesquisa por nome/Title ID.
- L3 na biblioteca: alternar todos, jogos e aplicativos.
- Options: menu rápido.
- Na pesquisa/perfil: teclado na tela; L1 apaga texto e R1 conclui.

## Sobre a descoberta de jogos e aplicativos

O NOVA lê metadados em `/user/app`, `/system_ex/app`, `/user/appmeta`, `/system_ex/appmeta`, `/system_data/priv/appmeta` e pontos de montagem EXT/USB conhecidos. A lista é baseada no que o processo do homebrew consegue abrir no seu firmware. O GoldHEN, os mounts ativos e permissões do sistema influenciam o resultado; portanto, não é possível garantir visibilidade de toda pasta de sistema em qualquer instalação.

Categorias como serviços em segundo plano e pseudo-apps podem aparecer como metadados, mas não são aplicativos interativos comuns e não são iniciados como jogos. A compatibilidade da chamada de inicialização continua variando entre títulos.

## Perfil e assistente

O perfil e o PIN são locais ao NOVA. Não são uma conta PSN. O assistente responde dúvidas comuns offline; não é IA conectada e não envia dados para um servidor. O PIN é uma trava de conveniência, não segurança criptográfica forte.

## Limitações

- O NOVA não substitui o shell original do PS4.
- Capas só são exibidas quando há `icon0.png` legível na instalação.
- Não instala, remove ou altera arquivos de jogos.
- Não oferece login PSN, streaming, captura, reprodução de mídia ou chat com IA online.
- Uma compilação aprovada não substitui os testes no PS4 Pro com firmware 13.02 e GoldHEN.

## Build

Com Docker Desktop instalado, execute no PowerShell dentro da pasta do projeto:

```powershell
powershell -ExecutionPolicy Bypass -File .\build.ps1
```

O workflow **Build NOVA PS4 PKG** restaura a fonte, baixa a fonte Inter e o decodificador PNG em revisões fixadas, compila no toolchain OpenOrbis e executa `PkgTool.Core pkg_validate`.

Arquivo gerado: `IV0000-NOVA00001_00-NOVAPS5EXP000001.pkg`.

## Instalação

Com GoldHEN carregado, use Debug Settings > Game > Package Installer. Não atualize o firmware para instalar o NOVA. Faça o primeiro teste sem alterar arquivos do sistema.


Build source: the C implementation is kept in `src/v3-source/` and restored by the build workflow before compilation.
