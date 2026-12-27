# NOVA — Home Console para PS4

O **NOVA 2.0** é uma central homebrew independente para PS4, criada com OpenOrbis. A proposta desta versão é uma interface de console com personalidade própria: cores quentes, composição editorial e navegação direta, sem imitar o visual futurista do PS5.

## O que funciona nesta versão

- **Início:** painel pessoal com os títulos encontrados e acesso rápido.
- **Jogos:** biblioteca local, leitura de título e Title ID por `param.sfo`, pesquisa por nome/Title ID com L2, filtro de favoritos e detalhes.
- **Inicialização de jogos:** solicita ao serviço do sistema PS4 que abra o título selecionado. A compatibilidade ainda depende do firmware, do título e do ambiente GoldHEN.
- **Favoritos:** marcados com Quadrado e salvos no perfil local.
- **Perfil local:** criação de nome de jogador e tela de entrada.
- **PIN local:** a configuração inicial cria um PIN de quatro dígitos para bloquear a abertura do NOVA. É possível desativá-lo em Ajustes.
- **Preferências:** três temas, animações ligadas/desligadas e nome do perfil.
- **Ajuda offline:** mini assistente com respostas para dúvidas frequentes de uso e solução de problemas.
- **Menu rápido:** revarredura da biblioteca, filtro de favoritos, animações e bloqueio da sessão.

## Sobre login e assistente

O perfil e o PIN pertencem apenas ao NOVA e ficam salvos no armazenamento local do usuário em `/user/data/NOVA00001/profile.cfg`. Isso **não é uma conta PSN**, não autentica na PlayStation Network e não substitui a segurança do usuário do PS4. O PIN é uma trava de conveniência local, não um mecanismo criptográfico forte.

O assistente é um guia offline com respostas preparadas para as dúvidas mais comuns. Ele não é uma IA conectada, não envia mensagens para a internet e não acessa dados pessoais. Um chat de IA ou login de nuvem real exigiria um serviço externo, autenticação segura, conectividade e manutenção de servidor.

## Controles

- Direcional: navegar.
- L1/R1: mudar de seção.
- X: confirmar, abrir detalhes e iniciar o título selecionado.
- O: voltar/fechar.
- Quadrado: marcar/desmarcar favorito.
- Triângulo: abrir a biblioteca ou alternar o filtro de favoritos.
- L2 na biblioteca: abrir a pesquisa por nome ou Title ID.
- Options: menu rápido.
- Na pesquisa/perfil: use o teclado na tela; L1 apaga tudo na pesquisa, R1 conclui.

## Limitações conhecidas

- O NOVA não substitui o shell original do PS4.
- A biblioteca procura títulos em `/user/app`, `/mnt/ext0/user/app` e `/mnt/ext1/user/app`, além de caminhos conhecidos de metadados. A montagem de discos externos varia conforme o console.
- Os cartões têm arte geométrica original; não baixam capas de jogos.
- Não há login PSN, streaming, reprodução de mídia, captura de tela, instalação/desinstalação de jogos ou integração com serviços online.
- A chamada de inicialização de jogos já existia no protótipo e precisa ser validada com diferentes títulos no PS4 real.
- O PIN guarda um hash local simples e não deve ser tratado como proteção forte.
- Uma compilação aprovada não substitui os testes no PS4 Pro com firmware 13.02 e GoldHEN.

## Compilar

O workflow **Build NOVA PS4 PKG** compila com a imagem oficial OpenOrbis, gera o pacote e executa `PkgTool.Core pkg_validate`. O arquivo produzido é:

`IV0000-NOVA00001_00-NOVAPS5EXP000001.pkg`

Para build local no Windows, instale Docker Desktop e execute no PowerShell dentro da pasta do projeto:

```powershell
powershell -ExecutionPolicy Bypass -File .\build.ps1
```

## Instalar

Com GoldHEN carregado, use Debug Settings > Game > Package Installer. Não atualize o firmware para instalar o NOVA. Faça o primeiro teste sem alterar arquivos do sistema.
