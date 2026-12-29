# Агенты ИИ

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-vchernega-agentiii-mcp-93cd6dca/badge.svg)](https://www.tensorblock.co/mcp/servers/github-vchernega-agentiii-mcp-93cd6dca)

Клиент MCP для [русскоязычного каталога ИИ-агентов](https://agentiii.ru/). Помогает найти агента, сравнить два решения и подобрать инструкцию на русском языке. Для работы нужен доступ к сети. Клиент не запускает выбранных агентов и не оформляет заказы.

## Как подключиться

В клиенте с поддержкой Streamable HTTP укажите адрес `https://agentiii.ru/mcp/`. Ключ не требуется. [Примеры и настройка](https://agentiii.ru/mcp/).

Если ваш клиент поддерживает только stdio, укажите команду Python 3.10 или новее и полный путь к локальному файлу `server.py`. Внешние библиотеки не нужны.

```json
{
  "mcpServers": {
    "agentiii": {
      "command": "python3",
      "args": ["/path/to/agentiii-mcp/server.py"]
    }
  }
}
```

## Инструменты

| Метод | Пример аргументов | Результат |
| --- | --- | --- |
| search_agents | `{"query":"цены"}` | Подборка агентов и комплектов |
| get_agent | `{"slug":"supplier-price-check"}` | Описание и контрольный пример |
| compare_agents | `{"first":"cursor","second":"github-copilot"}` | Две карточки для сравнения |
| list_departments | `{}` | Состав цифровых отделов |
| search_guides | `{"query":"Codex"}` | Русские статьи по теме |
| find_mcp | `{"query":"CRM"}` | Разделы каталога серверов |

## Данные и проверка

Клиент отправляет выбранный метод и аргументы на agentiii.ru по HTTPS. Не включайте в запрос персональные данные, документы клиентов и ключи доступа. Полученные данные служат для ознакомления. Права, тарифы и доступность проверяйте у поставщика.

Для запуска тестов из каталога с файлами клиента выполните `python3 -m unittest -v`. Они не обращаются к сети.

[Запись в официальном реестре MCP](https://registry.modelcontextprotocol.io/v0.1/servers/ru.agentiii%2Fai-agent-marketplace/versions/latest)

