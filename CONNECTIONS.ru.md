# Профили подключения для find_mcp

В разделе собраны публичные профили подключения проектов одной команды. Проверка 29 декабря 2026 года. Список помогает настроить клиент и не определяет порядок выдачи общего каталога. Серверы размещены на стороне проектов. Этот репозиторий содержит настройки подключения и документацию клиента.

Перед подключением сравните адрес с записью в MCP Registry. Вызовите `find_mcp` в AgentIII с идентификатором из примера. Для подбора только открытых серверов укажите `access` со значением `public`. Фильтр `readonly` со значением `yes` означает заявленный режим чтения. Проверяйте разрешения в своём клиенте.

## ru-koliaski-krovatki-www-baby-store

Коляски-Кроватки · 1.0.1

Подобрать коляску под свой сценарий и сравнить товары

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.koliaski-krovatki.www%2Fbaby-store/versions/latest) · [Инструкция](https://www.koliaski-krovatki.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.koliaski-krovatki.www/baby-store"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://www.koliaski-krovatki.ru/mcp/api.php"}
```

Инструменты · `search_products`, `select_products`, `scenario_products`, `compare_products`

## ru-mamisnami-baby-market

Мамы с нами · 1.0.1

Оценить предложения на вторичном рынке и собрать комплект

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.mamisnami%2Fbaby-market/versions/latest) · [Инструкция](https://mamisnami.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.mamisnami/baby-market"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://mamisnami.ru/mcp/"}
```

Инструменты · `search_marketplace`, `find_stores`, `request_goods`, `sell_item`, `buyer_demand`, `find_offers`, `price_summary`, `compare_models`, `build_kit`

## ru-kalendar-beremennost-pregnancy-calendar

Календарь беременности · 1.0.1

Посмотреть календарь по неделям и срок до родов

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.kalendar-beremennost%2Fpregnancy-calendar/versions/latest) · [Инструкция](https://kalendar-beremennost.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.kalendar-beremennost/pregnancy-calendar"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kalendar-beremennost.ru/mcp/"}
```

Инструменты · `pregnancy_week`, `days_to_due_date`, `calendar_links`

## ru-arxivorg-journal-finder

АрХиворг · 1.0.1

Сравнить журналы и найти сроки приёма заявок на гранты

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.arxivorg%2Fjournal-finder/versions/latest) · [Инструкция](https://arxivorg.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.arxivorg/journal-finder"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://arxivorg.ru/mcp/"}
```

Инструменты · `find_journal`, `check_journal`, `compare_journals`, `publication_requirements`, `find_grants`, `get_grant`, `grant_deadlines`, `find_conferences`, `list_article_collections`, `get_article_collection`, `search_preprints`

## com-bestagent-ai-agent-directory

BestAgent AI · 1.3.1

Подобрать ИИ-агентов и MCP для бизнес-задачи

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.bestagent-ai%2Fagent-directory/versions/latest) · [Инструкция](https://bestagent-ai.com/mcp)

Пример поиска через `find_mcp`

```json
{"query": "com.bestagent-ai/agent-directory"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://bestagent-ai.com/mcp"}
```

Инструменты · `find_agent`, `agent_details`, `compare_agents`, `alternatives`, `red_flags`, `pilot_plan`, `find_mcp_server`, `top_mcp_servers`, `market_page_audit`, `market_search`, `market_listing`, `market_register`, `market_wallet`, `market_order`, `market_job`, `market_answer`, `market_question`, `market_message`, `market_file`, `market_change`, `market_accept`, `market_cancel`

## ru-agentiii-ai-agent-marketplace

Агенты ИИ · 1.0.0

Найти ИИ-агента для отдела компании

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.agentiii%2Fai-agent-marketplace/versions/latest) · [Инструкция](https://agentiii.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.agentiii/ai-agent-marketplace"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://agentiii.ru/mcp/"}
```

Инструменты · `search_agents`, `get_agent`, `compare_agents`, `list_departments`, `search_guides`, `find_mcp`

## com-kak-oplatit-payment-guide

Как оплатить · 1.2.0

Оценить стоимость подписки и конвертировать валюту

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.kak-oplatit%2Fpayment-guide/versions/latest) · [Инструкция](https://kak-oplatit.com/mcp-server/)

Пример поиска через `find_mcp`

```json
{"query": "com.kak-oplatit/payment-guide"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kak-oplatit.com/mcp"}
```

Инструменты · `find_guides`, `read_guide`, `list_services`, `estimate_payment`, `convert_currency`, `calculate_remaining`, `card_for_task`, `payment_steps`

## com-zarubezhnaya-karta-card-guide

Зарубежная карта · 1.2.0

Сравнить расходы по картам и остаток бюджета

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.zarubezhnaya-karta%2Fcard-guide/versions/latest) · [Инструкция](https://zarubezhnaya-karta.com/mcp-server/)

Пример поиска через `find_mcp`

```json
{"query": "com.zarubezhnaya-karta/card-guide"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://zarubezhnaya-karta.com/mcp"}
```

Инструменты · `find_guides`, `read_guide`, `compare_cards`, `estimate_card_cost`, `convert_currency`, `calculate_remaining`, `card_for_task`, `payment_steps`

## ru-vpn-ne-rabotaet-vpn-transparency

VPN не работает · прозрачность сервисов · 1.0.0

Compare public VPN privacy disclosures and supporting evidence. No network probes or user tracking.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.vpn-ne-rabotaet%2Fvpn-transparency/versions/latest) · [Инструкция](https://vpn-ne-rabotaet.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.vpn-ne-rabotaet/vpn-transparency"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://vpn-ne-rabotaet.ru/mcp/"}
```

Инструменты · `vpn_transparency_rating`, `find_privacy_guides`, `get_item`

## com-bestagent-ai-bestagent-vpn

BestAgent VPN · 1.0.0

Найти объяснение ошибки приложения и рекомендации для подключения

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.bestagent-ai%2Fbestagent-vpn/versions/latest) · [Инструкция](https://bestagent-ai.com/mcp-servers/bestagent-vpn)

Пример поиска через `find_mcp`

```json
{"query": "com.bestagent-ai/bestagent-vpn"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://bestagent-ai.com/vpn/mcp"}
```

Инструменты · `check_route`, `list_route_groups`, `get_policy_version`, `diagnose_connection`, `analyze_app_usage`, `explain_error`

## com-bestagent-ai-privacy-tor-onion

Privacy Tor Onion · 1.0.0

Проверить открытые справочные данные и статистику сети Tor

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.bestagent-ai%2Fprivacy-tor-onion/versions/latest) · [Инструкция](https://bestagent-ai.com/mcp-servers/privacy-tor-onion)

Пример поиска через `find_mcp`

```json
{"query": "com.bestagent-ai/privacy-tor-onion"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://bestagent-ai.com/privacy-mcp/mcp"}
```

Инструменты · `tor_search`, `onion_directory`, `tor_verify`, `tor_status`, `tor_metrics`, `privacy_check`

## ru-kakplatit-payment-guides

КакПлатить · справочник · 1.0.0

Look up subscription and card comparison guides. No payment execution or account access.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.kakplatit%2Fpayment-guides/versions/latest) · [Инструкция](https://kakplatit.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.kakplatit/payment-guides"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kakplatit.ru/mcp/"}
```

Инструменты · `find_payment_guides`, `get_item`

## com-garmin-notes-notes

Garmin Notes · 0.1.0

Прочитать сводку своих заметок по личному токену

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.garmin-notes%2Fnotes/versions/latest) · [Инструкция](https://garmin-notes.com/ai-agent/)

Пример поиска через `find_mcp`

```json
{"query": "com.garmin-notes/notes"}
```

Streamable HTTP · личный Bearer-токен в защищённом поле клиента

```json
{"type": "http", "url": "https://garmin-notes.com/api/mcp"}
```

Инструменты · `notes_list`, `note_get`, `daily_report`

## ru-beremennostirody-maternity-guide

Беременность и роды · справочник · 1.0.0

Find public maternity hospital pages and family guides. No medical diagnosis or personal data.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.beremennostirody%2Fmaternity-guide/versions/latest) · [Инструкция](https://beremennostirody.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.beremennostirody/maternity-guide"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://beremennostirody.ru/mcp/"}
```

Инструменты · `find_family_guides`, `get_item`

## ru-jaxee-www-stroller-collection

Jaxee · коллекции · 1.0.0

Explore Jaxee stroller models by name and compare their published features.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.jaxee.www%2Fstroller-collection/versions/latest) · [Инструкция](https://www.jaxee.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.jaxee.www/stroller-collection"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://www.jaxee.ru/mcp/"}
```

Инструменты · `browse_collection`, `get_item`, `compare_models`

## ru-effole-www-stroller-collection

Effole · коллекции · 1.0.0

Explore Effole stroller models, materials and product descriptions from the brand’s collection.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.effole.www%2Fstroller-collection/versions/latest) · [Инструкция](https://www.effole.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.effole.www/stroller-collection"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://www.effole.ru/mcp/"}
```

Инструменты · `browse_collection`, `get_item`, `compare_models`

## ru-elnanio-www-nursery-collection

El Nanio · коллекции · 1.0.0

Explore El Nanio cribs, mattresses and nursery furniture from the brand’s collection.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.elnanio.www%2Fnursery-collection/versions/latest) · [Инструкция](https://www.elnanio.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.elnanio.www/nursery-collection"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://www.elnanio.ru/mcp/"}
```

Инструменты · `browse_collection`, `get_item`, `compare_models`

## ru-milashinisny-www-bedding-collection

Милашины Сны · коллекции · 1.0.0

Browse baby bedding collections with materials and product notes from the manufacturer.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.milashinisny.www%2Fbedding-collection/versions/latest) · [Инструкция](https://www.milashinisny.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.milashinisny.www/bedding-collection"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://www.milashinisny.ru/mcp/"}
```

Инструменты · `browse_collection`, `get_item`, `compare_models`

## ru-koliaski-optom-www-dealer-guide

Коляски оптом · справочник дилера · 1.0.0

Find wholesale stroller collections, dealer requirements and supply information.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.koliaski-optom.www%2Fdealer-guide/versions/latest) · [Инструкция](https://www.koliaski-optom.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.koliaski-optom.www/dealer-guide"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://www.koliaski-optom.ru/mcp/"}
```

Инструменты · `find_dealer_info`, `get_item`

## ru-adamex-kolyaska-stroller-catalog

Adamex · подбор колясок · 1.0.0

Find and compare Adamex strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.adamex-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://adamex-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.adamex-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://adamex-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-anex-kolyaska-stroller-catalog

Anex · подбор колясок · 1.0.0

Find and compare Anex strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.anex-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://anex-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.anex-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://anex-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-aroteam-kolyaska-stroller-catalog

Aro Team · подбор колясок · 1.0.0

Find and compare Aro Team strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.aroteam-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://aroteam-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.aroteam-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://aroteam-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-bebetto-kolyaska-stroller-catalog

Bebetto · подбор колясок · 1.0.0

Find and compare Bebetto strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.bebetto-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://bebetto-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.bebetto-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://bebetto-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-bebizaro-kolyaska-stroller-catalog

Bebizaro · подбор колясок · 1.0.0

Find and compare Bebizaro strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.bebizaro-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://bebizaro-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.bebizaro-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://bebizaro-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-coletto-kolyaska-stroller-catalog

Coletto · подбор колясок · 1.0.0

Find and compare Coletto strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.coletto-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://coletto-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.coletto-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://coletto-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-espiro-kolyaska-stroller-catalog

Espiro · подбор колясок · 1.0.0

Find and compare Espiro strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.espiro-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://espiro-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.espiro-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://espiro-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-kolyaska-alis-stroller-catalog

Alis · подбор колясок · 1.0.0

Find and compare Alis strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.kolyaska-alis%2Fstroller-catalog/versions/latest) · [Инструкция](https://kolyaska-alis.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.kolyaska-alis/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kolyaska-alis.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-kolyaska-indigo-stroller-catalog

Indigo · подбор колясок · 1.0.0

Find and compare Indigo strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.kolyaska-indigo%2Fstroller-catalog/versions/latest) · [Инструкция](https://kolyaska-indigo.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.kolyaska-indigo/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kolyaska-indigo.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-luxmom-kolyaska-stroller-catalog

Luxmom · подбор колясок · 1.0.0

Find and compare Luxmom strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.luxmom-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://luxmom-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.luxmom-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://luxmom-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-noordi-kolyaska-stroller-catalog

Noordi · подбор колясок · 1.0.0

Find and compare Noordi strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.noordi-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://noordi-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.noordi-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://noordi-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-peppy-kolyaska-stroller-catalog

Peppy · подбор колясок · 1.0.0

Find and compare Peppy strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.peppy-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://peppy-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.peppy-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://peppy-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-pituso-kolyaska-stroller-catalog

Pituso · подбор колясок · 1.0.0

Find and compare Pituso strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.pituso-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://pituso-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.pituso-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://pituso-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-riko-kolyaska-stroller-catalog

Riko · подбор колясок · 1.0.0

Find and compare Riko strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.riko-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://riko-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.riko-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://riko-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-roan-kolyaska-stroller-catalog

Roan · подбор колясок · 1.0.0

Find and compare Roan strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.roan-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://roan-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.roan-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://roan-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-skyteo-kolyaska-stroller-catalog

Skyteo · подбор колясок · 1.0.0

Find and compare Skyteo strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.skyteo-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://skyteo-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.skyteo-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://skyteo-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-tutis-kolyaska-stroller-catalog

Tutis · подбор колясок · 1.0.0

Find and compare Tutis strollers and variants with live product page checks and source links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.tutis-kolyaska%2Fstroller-catalog/versions/latest) · [Инструкция](https://tutis-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.tutis-kolyaska/stroller-catalog"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://tutis-kolyaska.ru/mcp/"}
```

Инструменты · `find_models`, `get_item`, `compare_models`

## ru-kolyaski-tula-tula-strollers

Коляски в Туле · 1.0.0

Find strollers in the Tula catalog and compare models, colors and current listing details.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.kolyaski-tula%2Ftula-strollers/versions/latest) · [Инструкция](https://kolyaski-tula.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.kolyaski-tula/tula-strollers"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kolyaski-tula.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-kolyaski-kaluga-kaluga-strollers

Коляски в Калуге · 1.0.0

Find strollers in the Kaluga catalog, compare variants and check each listing at its source.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.kolyaski-kaluga%2Fkaluga-strollers/versions/latest) · [Инструкция](https://kolyaski-kaluga.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.kolyaski-kaluga/kaluga-strollers"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kolyaski-kaluga.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-krovatka-kaluga-kaluga-cribs

Кроватки в Калуге · 1.0.0

Search and compare crib listings for Kaluga with direct links to the local shop.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.krovatka-kaluga%2Fkaluga-cribs/versions/latest) · [Инструкция](https://krovatka-kaluga.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.krovatka-kaluga/kaluga-cribs"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://krovatka-kaluga.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-krovatki-tula-tula-cribs

Кроватки в Туле · 1.0.0

Compare crib models and variants in the Tula shop with verified listing links.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.krovatki-tula%2Ftula-cribs/versions/latest) · [Инструкция](https://krovatki-tula.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.krovatki-tula/tula-cribs"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://krovatki-tula.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-progulochnaya-kolyaska-stroller-finder

Прогулочные коляски · 1.0.0

Find lightweight strollers by name or variant and compare product pages.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.progulochnaya-kolyaska%2Fstroller-finder/versions/latest) · [Инструкция](https://progulochnaya-kolyaska.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.progulochnaya-kolyaska/stroller-finder"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://progulochnaya-kolyaska.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-krovat-detskaya-children-beds

Детские кровати · 1.0.0

Find children’s beds and compare specific variants using current catalog pages.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.krovat-detskaya%2Fchildren-beds/versions/latest) · [Инструкция](https://krovat-detskaya.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.krovat-detskaya/children-beds"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://krovat-detskaya.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-metallicheskaya-krovat-metal-beds

Металлические кровати · 1.0.0

Compare single and bunk metal beds by model and size with the manufacturer’s listings.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.metallicheskaya-krovat%2Fmetal-beds/versions/latest) · [Инструкция](https://metallicheskaya-krovat.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.metallicheskaya-krovat/metal-beds"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://metallicheskaya-krovat.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-matras-kupit-mattress-finder

Матрасы по размерам · 1.0.0

Search mattresses by type, model and dimensions, then compare product information.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.matras-kupit%2Fmattress-finder/versions/latest) · [Инструкция](https://matras-kupit.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.matras-kupit/mattress-finder"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://matras-kupit.ru/mcp/"}
```

Инструменты · `find_products`, `get_item`, `compare_models`

## ru-lokai-ai-solutions

Lokai · решения для бизнеса · 1.0.0

Find business AI use cases, deployment services and case studies by process or industry.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.lokai%2Fai-solutions/versions/latest) · [Инструкция](https://lokai.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.lokai/ai-solutions"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://lokai.ru/mcp/"}
```

Инструменты · `find_ai_solutions`, `get_item`

## ru-kursy-ii-ai-workshops

Курсы ИИ · практикумы · 1.0.0

Browse Russian AI workshops, learning resources and practical examples. No enrollment.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.kursy-ii%2Fai-workshops/versions/latest) · [Инструкция](https://kursy-ii.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.kursy-ii/ai-workshops"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://kursy-ii.ru/mcp/"}
```

Инструменты · `find_workshops`, `get_item`

## ru-itdlyadetey-kids-it-courses

IT для детей · программы · 1.0.0

Explore children’s IT course topics and published age ranges. No personal data or enrollment.

[Профиль в MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/ru.itdlyadetey%2Fkids-it-courses/versions/latest) · [Инструкция](https://itdlyadetey.ru/mcp/)

Пример поиска через `find_mcp`

```json
{"query": "ru.itdlyadetey/kids-it-courses"}
```

Streamable HTTP · публичное подключение

```json
{"type": "http", "url": "https://itdlyadetey.ru/mcp/"}
```

Инструменты · `find_courses`, `get_item`
