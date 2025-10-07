# Структура проекта: Веб-сервис для управления ДДС

Этот документ описывает структуру проекта, роль каждой папки и файла, их взаимосвязь с общим функционалом (CRUD записей ДДС, фильтрация, справочники, валидация зависимостей). Проект построен на Django с кастомным frontend (Bootstrap + JS). Для улучшений указаны предложения (e.g., тесты, API).

## Корневая папка: dds_project/

- **manage.py**: Скрипт для запуска Django-команд (migrate, runserver, createsuperuser). **Связь:** Основной entry-point для управления проектом. **Улучшение:** Ничего — стандартный.
- **requirements.txt**: Список зависимостей (Django==4.2.7). **Связь:** Устанавливается pip install -r requirements.txt для запуска. **Улучшение:** Можно добавить pin для библиотек (e.g., gunicorn для продакшена).
- **README.md**: Основная документация (установка, использование, тест). **Связь:** Входная точка для пользователей/разработчиков. **Улучшение:** Можно добавить ссылки на issues или CI (GitHub Actions).
- **db.sqlite3** (игнорировать в .gitignore): Файл БД SQLite. **Связь:** Хранит записи ДДС, справочники. **Улучшение:** Для продакшена рекомендуется перейти на PostgreSQL (изменить в settings.py).
- **.gitignore**: Игнорирует временные файлы (pycache, db.sqlite3). **Связь:** Обеспечивает чистоту репозитория. **Улучшение:** Можно добавить node_modules, если используется JS-build.

## Папка приложения: dds_app/

Основное приложение Django (INSTALLED_APPS в settings.py). Содержит логику (модели, views, формы), шаблоны, миграции.

- **migrations/**: Автогенерируемые файлы миграций (0001_initial.py с RunPython для fixtures). **Связь:** Применяются migrate для создания/обновления таблиц (Status, Type, Category, Subcategory, DDSRecord). **Улучшение:** Можно добавить data migrations для сложных данных.
- **admin.py**: Регистрация моделей в админке (list_display, list_filter, inlines для Subcategory в Category). **Связь:** Управление справочниками (/admin/) с зависимостями. **Улучшение:** Можно добавить custom actions (e.g., bulk-delete).
- **apps.py**: Конфиг приложения (AppConfig). **Связь:** Стандартный, регистрирует app. **Улучшение:** Ничего.
- **forms.py**: DDSRecordForm (ModelForm с widgets, **init** для queryset фильтрации, clean() для валидации зависимостей/суммы). **Связь:** Формы создания/редактирования (/create/, /update/) с динамикой (AJAX в шаблоне). **Улучшение:** Можно добавить JS-валидацию (e.g., onsubmit check).
- **models.py**: Модели (Status, Type, Category with FK to Type, Subcategory with FK to Category, DDSRecord with FKs + default дата). **Связь:** ORM для БД (зависимости FK, unique_together). **Улучшение:** Можно добавить индексы (e.g., на created_date для ordering).
- **views.py**: Class-based views (ListView с фильтрами, CreateView/UpdateView с form_class, DeleteView; API для AJAX get_categories/get_subcategories). **Связь:** Логика страниц (/ с фильтрами, /create/, /update/, /delete/, API для динамики). **Улучшение:** Можно добавить тесты (TestCase для views).
- **urls.py**: Пути ('' для ListView, 'create/' для CreateView, '<pk>/update/' для UpdateView, '<pk>/delete/' для DeleteView, 'api/categories/' и 'api/subcategories/' для AJAX). **Связь:** Роутинг, include в project/urls.py. **Улучшение:** Можно добавить namespace (app_name='dds_app').
- ****init**.py**: Пустой, делает папку Python-модулем. **Связь:** Стандартный. **Улучшение:** Ничего.

### Папка templates/ (в dds_app/templates/)

Шаблоны HTML для рендера страниц (TEMPLATES в settings.py с APP_DIRS=True).

- **base.html**: Базовый шаблон (extends для всех, nav с ссылками на / и /admin/, Bootstrap CDN). **Связь:** Общий layout (header, footer). **Улучшение:** Можно добавить responsive meta или dark mode.
- **dds_list.html**: Таблица записей (extends base, for records, фильтры в form GET с select для status/type/category/subcategory). **Связь:** Главная / (ListView). **Улучшение:** Можно добавить пагинацию (paginate_by в ListView).
- **dds_form.html**: Форма создания/редактирования (extends base, поля с labels/errors, JS для AJAX фильтрации type→category→subcategory). **Связь:** /create/ и /update/ (CreateView/UpdateView). **Улучшение:** Можно добавить preview суммы (JS calc).
- **ddsrecord_confirm_delete.html**: Подтверждение удаления (extends base, детали записи, form POST). **Связь:** /<pk>/delete/ (DeleteView). **Улучшение:** Можно добавить undo (JS confirm).

### Папка fixtures/ (в dds_app/fixtures/)

- **initial_data.json**: JSON с начальными данными (Status/Type/Category/Subcategory по примеру задания). **Связь:** Загружается loaddata для справочников (RunPython в миграции). **Улучшение:** Можно добавить больше примеров (e.g., категории для "Пополнение").

## Папка настроек: dds_project/ (в корне dds_project/dds_project/)

- **settings.py**: Конфиг проекта (INSTALLED_APPS с 'dds_app', DATABASES=SQLite, TEMPLATES с APP_DIRS, LANGUAGE_CODE='ru-ru', STATIC_URL). **Связь:** Глобальные настройки (locale, БД, middleware). **Улучшение:** Можно добавить SECRET_KEY генератор, env vars (python-decouple).
- **urls.py**: Главный роутинг (admin/, include 'dds_app.urls'). **Связь:** Корневые пути. **Улучшение:** Можно добавить i18n patterns для мультиязычности.
- **wsgi.py**: WSGI-конфиг для деплоя (get_wsgi_application). **Связь:** Для продакшена (gunicorn). **Улучшение:** Можно добавить ASGI для async.

## Общая связь и улучшения проекта

- **Связь:** Модели (ORM БД) → Forms/Views (логика/валидация) → Templates (UI) → Urls (роутинг). Admin для справочников, fixtures для данных. Фильтры в ListView, динамика в JS.
- **Улучшения проекта:**
  - **Тесты:** Можно добавить tests.py (TestCase для views/forms/models, coverage>80%).
  - **API:** DRF для REST (serializers/views, по критериям задания).
  - **Деплой:** Docker + PostgreSQL (docker-compose.yml).
  - **UX:** React/Vue для SPA, или HTMX для больше динамики.
  - **Безопасность:** CSRF в формах (уже есть), rate-limiting.
  - **Документация:** Докстринги в коде, Swagger для API.

Проект минимальный и функциональный. Для расширения рекомендуется добавить отчёты (суммы по типам, графики с Chart.js).
