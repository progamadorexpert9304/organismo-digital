# NOVA 5.0 — PS5 Dashboard Experience

A NOVA é um ambiente de navegação independente para PS4 com GoldHEN. A versão 5.0 muda completamente a apresentação visual para se aproximar da tela inicial do PlayStation 5 mostrada no vídeo de referência: interface em tela cheia, faixa horizontal de jogos, destaque do item selecionado e um Centro de Controle inferior.

## O que mudou na versão 5.0

- Tela inicial sem barra lateral: fundo escuro em tela cheia e navegação horizontal.
- Jogos recentes organizados em uma faixa de capas/ícones.
- Destaque do jogo selecionado com título, ID e ação de iniciar.
- Tile da Biblioteca no final da faixa para abrir todos os jogos e aplicativos.
- Centro de Controle inferior acionado pelo botão OPTIONS, com atualização da biblioteca, favoritos, movimento, aparência, perfil local e configurações.
- Abas JOGOS e BIBLIOTECA navegadas com L1/R1.
- Biblioteca, pesquisa, favoritos, perfil local e PIN mantidos da versão anterior.

## Biblioteca e leitura de PKG

O scanner da versão 4.0 foi preservado. Ele procura metadados PARAM.SFO em pastas de aplicativos e na tabela clara de arquivos do `app.pkg`, sem descriptografar o conteúdo PFS do jogo. O perfil NOVA, favoritos e PIN continuam sendo dados locais.

## Limites importantes

A NOVA é um aplicativo homebrew executado dentro do sistema do PS4. Ela não substitui o firmware, não é um sistema operacional PS5 e não recria serviços PSN, Store, amigos, troféus ou configurações privilegiadas. O perfil é local e não solicita credenciais PSN.

## Instalação

1. Instale o PKG NOVA 5.0 pelo GoldHEN/Package Installer.
2. Abra NOVA.
3. Use L1/R1 para alternar entre JOGOS e BIBLIOTECA.
4. Use OPTIONS para abrir o Centro de Controle.
5. Na Biblioteca, use L2 para pesquisar e TRIÂNGULO para alternar favoritos.

O identificador do aplicativo continua sendo `NOVA00001`, para permitir atualização sobre a instalação anterior. Faça backup de dados importantes antes de instalar versões de teste.

## Compilação no Windows

Execute `build.ps1` na pasta do projeto com Docker Desktop e Python 3 instalados. O script restaura o código-fonte comprimido, aplica os ajustes de compatibilidade e o patch visual da NOVA 5.0, baixa as dependências verificadas e compila o PKG com OpenOrbis.
