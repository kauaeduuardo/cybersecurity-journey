# Laboratório de Ataques Controlado

## Objetivo

Trabalhar com duas técnicas do MITRE ATT&CK em ambiente controlado:

| ID | Técnica | Atividade proposta |
|---|---|---|
| **T1659** | Content Injection | Interceptar uma requisição HTTP em um proxy controlado e inserir conteúdo na página antes de entregá-la ao cliente. |
| **T1133** | External Remote Services | Simular acesso remoto por SSH, observar tentativas de autenticação e identificar os registros gerados pelo serviço. |

---

## T1659 - Content Injection

Demonstrar a diferença entre o conteúdo enviado pelo servidor original e o conteúdo recebido pelo cliente após passar pelo proxy.

### Arquitetura do experimento

<p align="center">
  <img width="850" alt="Arquitetura do experimento de Content Injection" src="https://github.com/user-attachments/assets/9d736748-6496-401f-96ea-57c1fba8d0d3" />
</p>

### Ambiente de testes

| Componente | Função | Porta |
|---|---|---|
| Servidor HTTP | Disponibiliza a página HTML original | 8000 |
| Proxy Python | Insere um bloco HTML na resposta antes de entregá-la ao cliente | 8080 |
| Cliente HTTP | Executa os testes | - |

**Ferramentas de verificação:** `curl`, `diff` e `tcpdump`.

### Organização cliente-servidor no terminal

<p align="center">
  <img width="850" alt="Terminal com servidor, proxy e cliente em três painéis" src="https://github.com/user-attachments/assets/89a646cf-60f8-43d5-a3fe-910c901c3f84" />
</p>

- **Painel 1:** servidor HTTP original.
- **Painel 2:** proxy de Content Injection.
- **Painel 3:** cliente HTTP para executar os testes.

---

## Resultados

| Verificação | Resultado |
|---|---|
| Resposta do servidor HTTP original | ✅ Respondeu corretamente |
| Processamento das requisições GET pelo proxy | ✅ Requisições reconhecidas e processadas |
| Modificação do conteúdo HTML | ✅ Conteúdo modificado com sucesso |
| Comparação entre original e modificado (`diff`) | ✅ Diferenças verificadas |
| Observação do tráfego (`tcpdump`) | ✅ Tráfego HTTP entre cliente, proxy e servidor observado |

### Saída do `diff`

```text
diff original.html modificado.html
11c11,15
< </body>
---
>
>             <div style="background: yellow; padding: 10px;">
>                 CONTEUDO INSERIDO PELO INTERMEDIARIO
>             </div>
```

O bloco `<div>` com fundo amarelo e o texto `CONTEUDO INSERIDO PELO INTERMEDIARIO` não existe na página original e aparece na versão entregue pelo proxy.

## Análise e detecção

- **Alteração do conteúdo:** a comparação com `diff` permitiu verificar as diferenças entre a página original e a página entregue após passar pelo proxy.
- **Tráfego de rede:** a captura com `tcpdump` permitiu observar a comunicação HTTP entre cliente, proxy e servidor.

## Conclusão

O experimento demonstrou com sucesso a técnica de **Content Injection (T1659)**, evidenciando como um intermediário pode alterar o conteúdo transmitido por HTTP.
