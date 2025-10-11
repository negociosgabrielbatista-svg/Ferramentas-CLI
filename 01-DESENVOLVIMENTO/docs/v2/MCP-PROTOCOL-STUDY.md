# MCP Protocol Study

## Especificação
- Protocol: JSON-RPC 2.0
- Transport: WebSocket / HTTP
- Message Format: JSON

## Key Concepts
1. **Server**: Gerencia conexões
2. **Context**: Estado compartilhado
3. **Handoff**: Transferência de controle
4. **Events**: Notificações bidirecionais

## Design Decisions
- Transport: WebSocket (real-time)
- Port: 3000
- Authentication: Token-based
- Context Format: JSON
