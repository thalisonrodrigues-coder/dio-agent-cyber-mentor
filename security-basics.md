# Fundamentos de Cibersegurança

## Conceitos essenciais
- **Vulnerabilidade:** uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada (ex.: query SQL concatenada, serviço exposto sem necessidade).
- **Ameaça:** qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano.
- **Risco:** a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao ativo ou negócio.

## Tríade CID (CIA)
- **Confidencialidade:** garantir que informações sensíveis só sejam acessadas por quem tem autorização (ex.: criptografia, controle de acesso, hash de senhas).
- **Integridade:** garantir que dados e sistemas não sejam alterados ou corrompidos de forma indevida (ex.: validação de entrada, consultas parametrizadas, logs confiáveis).
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando necessário por usuários legítimos (ex.: backups, redundância, atualização e monitoramento).

## Boas práticas defensivas
- **Menor privilégio:** conceder apenas as permissões estritamente necessárias.
- **Validação e parametrização:** tratar toda entrada externa como não confiável; usar consultas parametrizadas em bancos de dados.
- **Redução de superfície de ataque:** desativar serviços e portas desnecessários e evitar expor ambientes de laboratório diretamente à internet.
- **Defesa em profundidade:** combinar múltiplas camadas de controle (código seguro, autenticação forte, firewall, atualizações e logs).
