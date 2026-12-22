# Content Injection (T1659)

**Objetivo:** Simular via Linux Debian CLI um intermediário que modifica o conteúdo de uma resposta HTTP antes de entregá-la ao cliente.

Para este laboratório utilizei três componentes simples:
1. Um servidor HTTP local
2. Um proxy que modifica a resposta 
3. Um cliente para comparar o conteúdo original e o modificado
