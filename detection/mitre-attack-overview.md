# Táticas de *Acesso Inicial*

## O que são?
Consiste em um conjunto de técnicas que usam as vulnerabilidades na superfície de ataque em uma rede para obter uma posição inicial dentro desse ecossistema.

### 1. Injeção de Conteúdo (*Content Injection*)
Os atacantes podem obter acesso e manter comunicação contínua com as vítimas injetando conteúdo malicioso em sistemas por meio do tráfego de rede/internet.

Em vez de atrair as vítimas para cargas maliciosas de conteúdo, o adversário pode acessar as vítimas por meio de canais de transferência de dados comprometidos, nos quais consegue manipular o tráfego e injetar seu próprio conteúdo.

Há diversas maneiras de injetar conteúdo nos sistemas das vítimas, incluindo:
- O adversário estar entre uma comunicação legítima entre cliente e servidor (similar ao man-in-the-middle).
- De maneira paralela, em que o conteúdo é injetado no tráfego e segue para a vítima como falsas respostas de um servidor legítimo.

#### Estratégias de detecção 
1. Detecte a criação de arquivos suspeitos e a execução de processos acionadas pela atividade do navegador. Cargas gravadas em %AppData% ou em Temp. Crie correlações entre anomalias no tráfego da rede local e a criação de processos suspeitos.
2. Detecte comandos curl/wget salvando cargas executáveis, seguidos de suas execuções.
3. Utilize captura de pacotes ou IDS/IPS para detectar conteúdo suspeito injetado no tráfego.


### 2. Serviços Remotos Externos (*External Remote Services*) 
Os atacantes podem usar serviços que ligam a rede à conexões externas como forma de invadir uma rede local. Serviços como VPNs, Citrix e outros mecanismos, permitem que usuários se conectem e consumam conteúdo interno a partir de um local externo.

O acesso também pode ser obtido por meio de serviços expostos que não exigem autenticação. m ambientes em contêiner, isso pode incluir uma API Docker exposta, um servidor de API Kubernetes, um kubelet ou um aplicativo da web, como o painel do Kubernetes.

#### Estratégias de detecção 
1. Tentativas de acesso remoto externo provenientes de origens incomuns ou suspeitas, como múltiplas falhas de autenticação seguidas de um login bem-sucedido.

2. Tentativas recorrentes de autenticação em serviços de acesso remoto, como gateways SSH, VPN e RDP, originadas de endereços IP externos.

3. Conexões provenientes de endereços IP externos não autorizados direcionadas a serviços de contêiner expostos, como APIs do Docker e servidores de API do Kubernetes.


### 3. Phishing
Ao contrário do que muitos imaginam, o *phishing* não consiste em um ataque técnico, como a invasão de sistemas ou o comprometimento de contas privilegiadas, mas sim em uma técnica de engenharia social. Seu objetivo é manipular as vítimas por meio de mensagens fraudulentas, induzindo-as a compartilhar informações confidenciais.

Essa abordagem pode levar os usuários a clicar em links maliciosos, fornecer dados pessoais ou credenciais de acesso e até mesmo instalar softwares mal-intencionados em seus dispositivos.

#### Estratégias de detecção 
1. Identificação de comportamentos incomuns no recebimento de mensagens, especialmente aquelas que contêm anexos ou URLs suspeitos. A detecção ocorre por meio da correlação entre metadados de e-mail, criação de arquivos e atividades de rede realizadas após o recebimento de possíveis mensagens de phishing.

2. Monitoramento de tentativas de entrega de conteúdo malicioso por meio de anexos ou links presentes em clientes de e-mail, como Thunderbird e Mutt. O objetivo é identificar comportamentos anormais, como a criação de arquivos suspeitos e o estabelecimento de conexões de rede de saída após a interação com essas mensagens.

3. Phishing por meio de serviços SaaS: Identificação de campanhas de phishing distribuídas por plataformas de comunicação e colaboração em nuvem, como serviços de chat e compartilhamento de arquivos. 

## Referências
**Initial Access**. Disponível em: <https://attack.mitre.org/tactics/TA0001/>. Acesso em: 8 dez. 2026.

**Content Injection**. Disponível em: <https://attack.mitre.org/techniques/T1659/>. Acesso em: 8 dez. 2026.

**External Remote Services**. Disponível em: <https://attack.mitre.org/techniques/T1133/>. Acesso em: 8 dez. 2026.

**Phishing**. Disponível em: <https://attack.mitre.org/techniques/T1566/>. Acesso em: 8 dez. 2026.






