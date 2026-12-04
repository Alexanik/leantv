import re
from dataclasses import dataclass
from typing import Dict, Optional

@dataclass
class PackageMeta:
    package_name: str
    title_ru: str
    category: str          # "vendor_bloat", "google_bloat", "streaming", "safe_system", "other"
    description_ru: str
    recommended_action: str # "REMOVE", "DISABLE", "KEEP"
    risk_level: str        # "SAFE", "CAUTION", "CRITICAL"
    vendor: str            # "xiaomi", "haier", "google", "tcl", "sony", "generic"
    title_en: Optional[str] = None
    description_en: Optional[str] = None

    @property
    def title(self) -> str:
        from .i18n import get_lang
        if get_lang() == "en" and self.title_en:
            return self.title_en
        return self.title_ru

    @property
    def description(self) -> str:
        from .i18n import get_lang
        if get_lang() == "en" and self.description_en:
            return self.description_en
        return self.description_ru

CATEGORIES = {
    "vendor_bloat": "Реклама и аналитика ТВ (Xiaomi / Haier / TCL / Sony)",
    "google_bloat": "Службы Google (Ассистент, реклама, телеметрия)",
    "streaming": "Предустановленные медиа-приложения",
    "other": "Прочие сторонние приложения",
    "safe_system": "Критические системные компоненты (Защищено)"
}

def get_category_title(cat: str) -> str:
    from .i18n import get_lang
    if get_lang() == "en":
        categories_en = {
            "vendor_bloat": "Vendor Ads & Telemetry (Xiaomi / Haier / TCL / Sony)",
            "google_bloat": "Google Services (Assistant, telemetry, bloat)",
            "streaming": "Preinstalled Media & Streaming Apps",
            "other": "Other Third-Party Applications",
            "safe_system": "Critical System Components (Protected)"
        }
        return categories_en.get(cat, cat)
    return CATEGORIES.get(cat, cat)

DATABASE: Dict[str, PackageMeta] = {
    "com.miui.tv.analytics": PackageMeta(
        package_name="com.miui.tv.analytics",
        title_ru="Xiaomi TV Аналитика",
        title_en="Xiaomi TV Analytics",
        category="vendor_bloat",
        description_ru="Постоянный сбор телеметрии, логов и показов рекламы. Сильно грузит слабую память ТВ.",
        description_en="Telemetry, logs, and ad impressions collector.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xiaomi.statistic": PackageMeta(
        package_name="com.xiaomi.statistic",
        title_ru="Xiaomi Статистика",
        title_en="Xiaomi Statistics",
        category="vendor_bloat",
        description_ru="Фоновый трекер действий пользователя и сетевой активности.",
        description_en="Background user behavior tracker.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xm.webcontent": PackageMeta(
        package_name="com.xm.webcontent",
        title_ru="Xiaomi Web Content",
        title_en="Xiaomi Web Content",
        category="vendor_bloat",
        description_ru="Загрузчик рекламных баннеров и промо-страниц PatchWall.",
        description_en="Web overlay rendering ads and partner banners.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xiaomo.tv.milegal": PackageMeta(
        package_name="com.xiaomo.tv.milegal",
        title_ru="Xiaomi Mi Legal",
        title_en="Xiaomi Mi Legal",
        category="vendor_bloat",
        description_ru="Юридическая документация и проверка лицензий Xiaomi.",
        description_en="Legal agreement prompt daemon.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "fusion.android.tv.demo": PackageMeta(
        package_name="fusion.android.tv.demo",
        title_ru="Витринный Демо-режим",
        title_en="Retail Demo Mode",
        category="vendor_bloat",
        description_ru="Рекламный демо-ролик для магазинов электроники. Бесполезен дома.",
        description_en="Store floor video loop demo.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xiaomi.android.tvsetup.partnercustomizer": PackageMeta(
        package_name="com.xiaomi.android.tvsetup.partnercustomizer",
        title_ru="Партнерский настройщик Xiaomi",
        title_en="Xiaomi Partner Customizer",
        category="vendor_bloat",
        description_ru="Автоустановщик сторонних сервисов и рекламных партнеров.",
        description_en="Installs regional partner apps in background.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xiaomi.amazon.alexa": PackageMeta(
        package_name="com.xiaomi.amazon.alexa",
        title_ru="Интеграция Amazon Alexa",
        title_en="Amazon Alexa Integration",
        category="vendor_bloat",
        description_ru="Фоновый сервис голосового помощника Alexa от Xiaomi.",
        description_en="Xiaomi Alexa background service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.tvhome.atv": PackageMeta(
        package_name="com.mitv.tvhome.atv",
        title_ru="Xiaomi PatchWall",
        title_en="Xiaomi PatchWall",
        category="vendor_bloat",
        description_ru="Тяжелый рекламный рабочий стол Xiaomi. Постоянно подгружает рекламу и рекомендации.",
        description_en="Heavy ad-loaded stock launcher. Consumes 150+ MB RAM.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.tvhome.mitvplus": PackageMeta(
        package_name="com.mitv.tvhome.mitvplus",
        title_ru="Xiaomi MiTV+",
        title_en="Xiaomi MiTV+",
        category="vendor_bloat",
        description_ru="Витрина бесплатных интернет-каналов и промо-блоков Xiaomi.",
        description_en="Preinstalled ad-based streaming channels.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.tvhome.michannel": PackageMeta(
        package_name="com.mitv.tvhome.michannel",
        title_ru="Xiaomi Mi Channel",
        title_en="Xiaomi Mi Channel",
        category="vendor_bloat",
        description_ru="Рекламная лента каналов PatchWall.",
        description_en="Xiaomi proprietary FAST TV channels.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.overseaservice": PackageMeta(
        package_name="com.mitv.overseaservice",
        title_ru="Xiaomi Overseas Service",
        title_en="Xiaomi Overseas Service",
        category="vendor_bloat",
        description_ru="Служба региональной телеметрии и проверки региона для серверов Xiaomi.",
        description_en="Overseas regional cloud sync and telemetry.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xiaomi.mimusic2": PackageMeta(
        package_name="com.xiaomi.mimusic2",
        title_ru="Xiaomi Mi Музыка",
        title_en="Xiaomi Mi Music",
        category="vendor_bloat",
        description_ru="Предустановленный плеер музыки со встроенными онлайн-рекомендациями.",
        description_en="Stock music player with online banners.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.videoplayer": PackageMeta(
        package_name="com.mitv.videoplayer",
        title_ru="Xiaomi Mi Видеоплеер",
        title_en="Xiaomi Mi Video Player",
        category="vendor_bloat",
        description_ru="Стоковый плеер Xiaomi со встроенной рекламой контента.",
        description_en="Stock video player with online recommendations.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.gallery": PackageMeta(
        package_name="com.mitv.gallery",
        title_ru="Xiaomi Галерея",
        title_en="Xiaomi Gallery",
        category="vendor_bloat",
        description_ru="Стоковая галерея фотографий Xiaomi.",
        description_en="Stock image gallery with cloud sync.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xiaomi.mitv.mediaexplorer": PackageMeta(
        package_name="com.xiaomi.mitv.mediaexplorer",
        title_ru="Xiaomi Медиапроводник",
        title_en="Xiaomi Media Explorer",
        category="vendor_bloat",
        description_ru="Файловый менеджер Xiaomi с рекомендациями контента.",
        description_en="Stock file explorer.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.dream": PackageMeta(
        package_name="com.mitv.dream",
        title_ru="Xiaomi Заставка / Screensaver",
        title_en="Xiaomi Screensaver",
        category="vendor_bloat",
        description_ru="Рекламная экранная заставка Xiaomi.",
        description_en="Wallpaper screensaver showing partner ads.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.milinkservice": PackageMeta(
        package_name="com.mitv.milinkservice",
        title_ru="Xiaomi Mi Link",
        title_en="Xiaomi Mi Link",
        category="vendor_bloat",
        description_ru="Служба беспроводной связи устройств экосистемы Mi.",
        description_en="Proprietary screen casting background service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.mitv.smartshare": PackageMeta(
        package_name="com.mitv.smartshare",
        title_ru="Xiaomi SmartShare",
        title_en="Xiaomi SmartShare",
        category="vendor_bloat",
        description_ru="Служба трансляции экрана с телефонов Xiaomi.",
        description_en="File sharing daemon consuming background RAM.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    "com.xiaomi.wfdsinkhelperservice": PackageMeta(
        package_name="com.xiaomi.wfdsinkhelperservice",
        title_ru="Xiaomi WFD Sink Helper",
        title_en="Xiaomi WFD Sink Helper",
        category="vendor_bloat",
        description_ru="Фоновый сервис Miracast от Xiaomi.",
        description_en="Miracast helper daemon.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="xiaomi"
    ),
    # --- Haier / CVTE / MediaTek Bloatware ---
    "com.haier.apps": PackageMeta(
        package_name="com.haier.apps",
        title_ru="Haier Apps (Витрина приложений)",
        title_en="Haier Apps Promo",
        category="vendor_bloat",
        description_ru="Фирменный каталог и промо-витрина партнерских приложений Haier (Кинопоиск и др.).",
        description_en="Haier promotional app store and partner shortcuts.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.apps.evoSmart": PackageMeta(
        package_name="com.haier.apps.evoSmart",
        title_ru="Haier evoSmart",
        title_en="Haier evoSmart",
        category="vendor_bloat",
        description_ru="Портал смарт-сервисов и предустановленных приложений Haier.",
        description_en="Haier evoSmart portal and promotional services.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "ru.haier.evo": PackageMeta(
        package_name="ru.haier.evo",
        title_ru="Haier evo",
        title_en="Haier evo",
        category="vendor_bloat",
        description_ru="Региональное приложение Haier evo (умный дом, промо-контент, может перехватывать кнопку Домой).",
        description_en="Haier evo regional smart portal and promo hub.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.launcher.haiermatrix": PackageMeta(
        package_name="com.haier.launcher.haiermatrix",
        title_ru="Haier TV+ / Matrix",
        title_en="Haier TV+ / Matrix",
        category="vendor_bloat",
        description_ru="Контентная витрина Zeasn / Haier с рекомендациями (не системный рабочий стол). Потребляет память в фоне.",
        description_en="Zeasn/Haier content launcher and recommendation hub.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.tvhousekeeper": PackageMeta(
        package_name="com.haier.tvhousekeeper",
        title_ru="Haier TV Housekeeper",
        title_en="Haier TV Housekeeper",
        category="vendor_bloat",
        description_ru="Фирменный «очиститель» и оптимизатор Haier, который сам висит в фоне и расходует ОЗУ.",
        description_en="Preinstalled Haier TV cleaner utility running in background.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haierubic.usmartdevice": PackageMeta(
        package_name="com.haierubic.usmartdevice",
        title_ru="Haier Smart Device",
        title_en="Haier Smart Device",
        category="vendor_bloat",
        description_ru="Фоновый сервис экосистемы умного дома Haier.",
        description_en="Haier smart-device background integration service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.yudee.tv": PackageMeta(
        package_name="com.haier.yudee.tv",
        title_ru="Haier Share Service",
        title_en="Haier Share Service",
        category="vendor_bloat",
        description_ru="Фоновый сервис обмена файлами и трансляции Haier.",
        description_en="Haier background media sharing service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.sharetv.webview": PackageMeta(
        package_name="com.haier.sharetv.webview",
        title_ru="Haier ShareTV WebView",
        title_en="Haier ShareTV WebView",
        category="vendor_bloat",
        description_ru="Веб-компонент сервиса трансляции ShareTV от Haier.",
        description_en="WebView module used by Haier share service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.oemtabprovider": PackageMeta(
        package_name="com.haier.oemtabprovider",
        title_ru="Haier Вкладка на главном экране",
        title_en="Haier OEM Tab Provider",
        category="vendor_bloat",
        description_ru="Добавляет рекламную вкладку «Haier» на главный экран Google TV.",
        description_en="Adds the promotional Haier tab to Google TV home screen.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.emanual": PackageMeta(
        package_name="com.haier.emanual",
        title_ru="Haier Электронная инструкция",
        title_en="Haier E-Manual",
        category="vendor_bloat",
        description_ru="Встроенное руководство пользователя телевизора Haier.",
        description_en="Preinstalled Haier TV electronic manual.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.emanual9603": PackageMeta(
        package_name="com.haier.emanual9603",
        title_ru="Haier Электронная инструкция (9603)",
        title_en="Haier E-Manual (9603)",
        category="vendor_bloat",
        description_ru="Встроенное руководство пользователя для моделей Haier на платформе MT9603.",
        description_en="Preinstalled Haier TV electronic manual (MT9603).",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.uhome.uplustv.seasia": PackageMeta(
        package_name="com.haier.uhome.uplustv.seasia",
        title_ru="Haier uHome / Smart TV",
        title_en="Haier uHome / Smart TV",
        category="vendor_bloat",
        description_ru="Сервис интеграции умного дома Haier uHome.",
        description_en="Haier uHome smart home integration app.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.haier.overseastv.bluetoothspeaker": PackageMeta(
        package_name="com.haier.overseastv.bluetoothspeaker",
        title_ru="Haier TV Bluetooth Speaker",
        title_en="Haier TV Bluetooth Speaker",
        category="vendor_bloat",
        description_ru="Сервис использования телевизора в качестве Bluetooth-колонки.",
        description_en="Background service allowing TV to act as a Bluetooth speaker.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.cvte.haier.tv.appmanager": PackageMeta(
        package_name="com.cvte.haier.tv.appmanager",
        title_ru="CVTE Haier App Manager",
        title_en="CVTE Haier App Manager",
        category="vendor_bloat",
        description_ru="Системный диспетчер CVTE/Haier, который может автоматически восстанавливать рекламные приложения после перезагрузки.",
        description_en="CVTE/Haier boot receiver managing and re-enabling vendor apps.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "android.autoinstalls.config.haier.hanyang": PackageMeta(
        package_name="android.autoinstalls.config.haier.hanyang",
        title_ru="Haier Автоустановка партнеров",
        title_en="Haier Partner Auto-Install",
        category="vendor_bloat",
        description_ru="Конфигурация фоновой автоустановки партнерских приложений Haier.",
        description_en="Haier partner auto-install configuration stub.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "it.hon.service": PackageMeta(
        package_name="it.hon.service",
        title_ru="Haier hOn IoT Сервис",
        title_en="Haier hOn IoT Service",
        category="vendor_bloat",
        description_ru="Фоновая служба экосистемы умного дома Haier / Candy hOn.",
        description_en="Haier / Candy hOn smart home background service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "it.hon.onboarding": PackageMeta(
        package_name="it.hon.onboarding",
        title_ru="Haier hOn Настройка",
        title_en="Haier hOn Onboarding",
        category="vendor_bloat",
        description_ru="Мастер подключения умного дома Haier hOn.",
        description_en="Haier hOn smart home onboarding wizard.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "tv.anoki.acr.controller": PackageMeta(
        package_name="tv.anoki.acr.controller",
        title_ru="Anoki ACR (Телеметрия экрана)",
        title_en="Anoki ACR Telemetry",
        category="vendor_bloat",
        description_ru="Служба автоматического распознавания контента на экране (ACR) и сбора статистики просмотров.",
        description_en="Automatic Content Recognition (ACR) background tracker.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.cltv.fast": PackageMeta(
        package_name="com.cltv.fast",
        title_ru="CLTV FAST Каналы",
        title_en="CLTV FAST Channels",
        category="vendor_bloat",
        description_ru="Витрина бесплатных рекламных онлайн-каналов на ТВ Haier.",
        description_en="Preinstalled ad-supported FAST streaming channels.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.mediatek.android.leanbacklauncher.partnercustomizer": PackageMeta(
        package_name="com.mediatek.android.leanbacklauncher.partnercustomizer",
        title_ru="MediaTek Partner Customizer",
        title_en="MediaTek Partner Customizer",
        category="vendor_bloat",
        description_ru="Автоустановщик партнерских приложений и рекламных блоков MediaTek.",
        description_en="MediaTek partner auto-installer and home screen customizer.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.mediatek.tv.launcher.partner": PackageMeta(
        package_name="com.mediatek.tv.launcher.partner",
        title_ru="MediaTek Partner Rows",
        title_en="MediaTek Partner Rows",
        category="vendor_bloat",
        description_ru="Партнерские рекламные ряды на главном экране MediaTek.",
        description_en="Partner recommendation rows on stock launcher.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.mediatek.tv.retaildemo": PackageMeta(
        package_name="com.mediatek.tv.retaildemo",
        title_ru="MediaTek Витринный Демо-режим",
        title_en="MediaTek Retail Demo",
        category="vendor_bloat",
        description_ru="Демо-ролик для витрин магазинов на платформе MediaTek.",
        description_en="Store floor retail demo mode for MediaTek TVs.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="haier"
    ),
    "com.google.android.katniss": PackageMeta(
        package_name="com.google.android.katniss",
        title_ru="Google Ассистент (Katniss)",
        title_en="Google Assistant (Katniss)",
        category="google_bloat",
        description_ru="Голосовой помощник Google. Постоянно держит открытым микрофон и фоновые процессы, вызывает сильные лаги интерфейса.",
        description_en="Voice assistant with background mic listener.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.tvrecommendations": PackageMeta(
        package_name="com.google.android.tvrecommendations",
        title_ru="Google TV Рекомендации и Реклама",
        title_en="Google TV Recommendations",
        category="google_bloat",
        description_ru="Рекламные промо-ленты фильмов и сериалов на стоковом рабочем столе Android TV.",
        description_en="Google TV launcher ad and movie recommendation row.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.play.games": PackageMeta(
        package_name="com.google.android.play.games",
        title_ru="Google Play Игры",
        title_en="Google Play Games",
        category="google_bloat",
        description_ru="Игровой профиль и синхронизация достижений Google Play.",
        description_en="Gaming hub and cloud save service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.videos": PackageMeta(
        package_name="com.google.android.videos",
        title_ru="Google TV / Google Play Фильмы",
        title_en="Google TV / Play Movies",
        category="google_bloat",
        description_ru="Магазин платной аренды фильмов Google.",
        description_en="Preinstalled Google store for buying movies.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.feedback": PackageMeta(
        package_name="com.google.android.feedback",
        title_ru="Google Feedback / Телеметрия",
        title_en="Google Feedback & Telemetry",
        category="google_bloat",
        description_ru="Сбор логов сбоев и фоновая отправка диагностических данных в Google.",
        description_en="Error reporting daemon and telemetry.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.marvin.talkback": PackageMeta(
        package_name="com.google.android.marvin.talkback",
        title_ru="Google TalkBack",
        title_en="Google TalkBack",
        category="google_bloat",
        description_ru="Голосовое озвучивание интерфейса для слабовидящих. Если не используется — сильно тормозит переключение карточек.",
        description_en="Screen reader for visually impaired.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.youtube.tvmusic": PackageMeta(
        package_name="com.google.android.youtube.tvmusic",
        title_ru="YouTube Music для ТВ",
        title_en="YouTube Music for TV",
        category="google_bloat",
        description_ru="Предустановленное приложение YouTube Music.",
        description_en="Preinstalled YouTube Music application.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.android.printspooler": PackageMeta(
        package_name="com.android.printspooler",
        title_ru="Диспетчер печати",
        title_en="Print Spooler",
        category="google_bloat",
        description_ru="Печать документов на сетевой принтер. На телевизоре совершенно бесполезна.",
        description_en="Printer management daemon (unused on TV).",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.tvlauncher": PackageMeta(
        package_name="com.google.android.tvlauncher",
        title_ru="Стоковый Android TV Launcher",
        title_en="Stock Android TV Launcher",
        category="google_bloat",
        description_ru="Тяжелый официальный рабочий стол с рекламой (тратит 80-120 МБ ОЗУ). Отключается для освобождения памяти и передачи кнопки Домой лаунчеру LeanHome.",
        description_en="Stock launcher consuming 100+ MB RAM.",
        recommended_action="DISABLE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.apps.tv.launcherx": PackageMeta(
        package_name="com.google.android.apps.tv.launcherx",
        title_ru="Стоковый Google TV Launcher (LauncherX)",
        title_en="Stock Google TV Launcher (LauncherX)",
        category="google_bloat",
        description_ru="Тяжелый рабочий стол Google TV 12/14 с рекламой и рекомендациями. Отключается для освобождения ОЗУ и работы LeanHome.",
        description_en="Stock Google TV Home interface consuming 100+ MB RAM.",
        recommended_action="DISABLE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.apps.tv.dreamx": PackageMeta(
        package_name="com.google.android.apps.tv.dreamx",
        title_ru="Google TV Ambient Заставка",
        title_en="Google TV Ambient Screensaver",
        category="google_bloat",
        description_ru="Фоновая заставка Google TV с загрузкой изображений из сети.",
        description_en="Google TV Ambient mode screensaver.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.partnersetup": PackageMeta(
        package_name="com.google.android.partnersetup",
        title_ru="Google Partner Setup",
        title_en="Google Partner Setup",
        category="google_bloat",
        description_ru="Служба партнерской настройки и предустановки софта Google.",
        description_en="Google partner setup and app provisioning helper.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.music": PackageMeta(
        package_name="com.google.android.music",
        title_ru="Google Play Музыка",
        title_en="Google Play Music",
        category="google_bloat",
        description_ru="Устаревший закрытый сервис музыки Google Play Music. Не работает, зря занимает память.",
        description_en="Defunct Google music service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.books": PackageMeta(
        package_name="com.google.android.books",
        title_ru="Google Play Книги",
        title_en="Google Play Books",
        category="google_bloat",
        description_ru="Приложение чтения книг Google Play Books. Бесполезно на ТВ.",
        description_en="Google digital book store.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.apps.books": PackageMeta(
        package_name="com.google.android.apps.books",
        title_ru="Google Play Книги (v2)",
        title_en="Google Play Books (v2)",
        category="google_bloat",
        description_ru="Приложение чтения электронных книг Google Play Books.",
        description_en="Google digital book store.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.apps.magazines": PackageMeta(
        package_name="com.google.android.apps.magazines",
        title_ru="Google Play Пресса / Новости",
        title_en="Google News & Magazines",
        category="google_bloat",
        description_ru="Устаревший сервис новостей и журналов Google Play Крейсер/Пресса.",
        description_en="Defunct Google newsstand service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.apps.tachyon": PackageMeta(
        package_name="com.google.android.apps.tachyon",
        title_ru="Google Duo / Meet",
        title_en="Google Duo / Meet",
        category="google_bloat",
        description_ru="Видеозвонки Google Duo. Не нужны на ТВ без веб-камеры.",
        description_en="Video calling app (unused on TV without webcam).",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.syncadapters.calendar": PackageMeta(
        package_name="com.google.android.syncadapters.calendar",
        title_ru="Google Синхронизация Календаря",
        title_en="Google Calendar Sync",
        category="google_bloat",
        description_ru="Фоновая синхронизация календаря Google. Постоянно висит в памяти ТВ.",
        description_en="Background calendar sync adapter.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.syncadapters.contacts": PackageMeta(
        package_name="com.google.android.syncadapters.contacts",
        title_ru="Google Синхронизация Контактов",
        title_en="Google Contacts Sync",
        category="google_bloat",
        description_ru="Фоновая синхронизация телефонной книги Google на ТВ.",
        description_en="Background contacts sync adapter.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.tv.bugreportsender": PackageMeta(
        package_name="com.google.android.tv.bugreportsender",
        title_ru="Google Отправка отчетов об ошибках",
        title_en="Google Error Reporter",
        category="google_bloat",
        description_ru="Служба сбора и отправки отчетов о сбоях в Google.",
        description_en="Background crash dump uploader.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.onetimeinitializer": PackageMeta(
        package_name="com.google.android.onetimeinitializer",
        title_ru="Google One Time Initializer",
        title_en="Google One Time Initializer",
        category="google_bloat",
        description_ru="Служба первичного запуска Google. Бесполезна после первой настройки.",
        description_en="One-time initial setup wizard helper.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.leanbacklauncher.recommendations": PackageMeta(
        package_name="com.google.android.leanbacklauncher.recommendations",
        title_ru="Google Leanback Рекомендации",
        title_en="Google Leanback Recommendations",
        category="google_bloat",
        description_ru="Фоновая служба устаревших рекомендаций Google Leanback.",
        description_en="Recommendations service.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.leanbacklauncher": PackageMeta(
        package_name="com.google.android.leanbacklauncher",
        title_ru="Google Leanback Launcher",
        title_en="Google Leanback Launcher",
        category="google_bloat",
        description_ru="Устаревший стоковый рабочий стол Leanback.",
        description_en="Legacy Android TV home launcher.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.google.android.tungsten.setupwraith": PackageMeta(
        package_name="com.google.android.tungsten.setupwraith",
        title_ru="Google Мастер настройки ТВ",
        title_en="Google TV Setup Wizard",
        category="google_bloat",
        description_ru="Мастер первоначальной настройки ТВ от Google. Не нужен при повседневном использовании.",
        description_en="Initial setup wizard.",
        recommended_action="REMOVE",
        risk_level="SAFE",
        vendor="google"
    ),
    "com.netflix.ninja": PackageMeta(
        package_name="com.netflix.ninja",
        title_ru="Netflix",
        title_en="Netflix",
        category="streaming",
        description_ru="Предустановленный клиент стриминга Netflix.",
        description_en="Official Netflix streaming client for Android TV.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "com.amazon.amazonvideo.livingroom": PackageMeta(
        package_name="com.amazon.amazonvideo.livingroom",
        title_ru="Amazon Prime Video",
        title_en="Amazon Prime Video",
        category="streaming",
        description_ru="Предустановленный клиент стриминга Amazon Prime Video.",
        description_en="Official Amazon Prime Video streaming client.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "ru.kinopoisk.tv": PackageMeta(
        package_name="ru.kinopoisk.tv",
        title_ru="Кинопоиск",
        title_en="Kinopoisk TV",
        category="streaming",
        description_ru="Онлайн-кинотеатр Кинопоиск от Яндекс.",
        description_en="Russian movie and series streaming application.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "ru.rutube.app": PackageMeta(
        package_name="ru.rutube.app",
        title_ru="RuTube для ТВ",
        title_en="RuTube TV",
        category="streaming",
        description_ru="Видеохостинг RuTube.",
        description_en="Russian video streaming platform for Android TV.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "ru.rutube.tv": PackageMeta(
        package_name="ru.rutube.tv",
        title_ru="RuTube для ТВ",
        title_en="RuTube TV",
        category="streaming",
        description_ru="Видеохостинг RuTube.",
        description_en="Russian video streaming platform for Android TV.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "ru.rutube.client": PackageMeta(
        package_name="ru.rutube.client",
        title_ru="RuTube Клиент",
        title_en="RuTube Client",
        category="streaming",
        description_ru="Видеохостинг RuTube.",
        description_en="Russian video streaming platform for Android TV.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "tv.rutube.app": PackageMeta(
        package_name="tv.rutube.app",
        title_ru="RuTube ТВ",
        title_en="RuTube TV",
        category="streaming",
        description_ru="Видеохостинг RuTube.",
        description_en="Russian video streaming platform for Android TV.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "com.google.android.youtube.tv": PackageMeta(
        package_name="com.google.android.youtube.tv",
        title_ru="YouTube для Android TV",
        title_en="YouTube for Android TV",
        category="streaming",
        description_ru="Официальное приложение YouTube для ТВ.",
        description_en="Official YouTube app for Android TV.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="google"
    ),
    "ru.ivi.client": PackageMeta(
        package_name="ru.ivi.client",
        title_ru="Иви (ivi) для ТВ",
        title_en="ivi TV",
        category="streaming",
        description_ru="Онлайн-кинотеатр ivi.",
        description_en="Russian online cinema ivi.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "tv.okko.androidtv": PackageMeta(
        package_name="tv.okko.androidtv",
        title_ru="Okko для ТВ",
        title_en="Okko TV",
        category="streaming",
        description_ru="Онлайн-кинотеатр Okko.",
        description_en="Russian online cinema Okko.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "ru.rt.video.app.tv": PackageMeta(
        package_name="ru.rt.video.app.tv",
        title_ru="Wink для ТВ",
        title_en="Wink TV",
        category="streaming",
        description_ru="Онлайн-кинотеатр и ТВ Wink от Ростелеком.",
        description_en="Russian online streaming service Wink.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "ru.premier.tv": PackageMeta(
        package_name="ru.premier.tv",
        title_ru="PREMIER для ТВ",
        title_en="PREMIER TV",
        category="streaming",
        description_ru="Онлайн-кинотеатр PREMIER.",
        description_en="Russian online streaming service PREMIER.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "ru.mts.mtstv": PackageMeta(
        package_name="ru.mts.mtstv",
        title_ru="KION для ТВ",
        title_en="KION TV",
        category="streaming",
        description_ru="Онлайн-кинотеатр KION от МТС.",
        description_en="Russian online streaming service KION.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "org.videolan.vlc": PackageMeta(
        package_name="org.videolan.vlc",
        title_ru="VLC Media Player",
        title_en="VLC Media Player",
        category="streaming",
        description_ru="Популярный медиаплеер VLC.",
        description_en="Open source multi-format media player.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "org.xbmc.kodi": PackageMeta(
        package_name="org.xbmc.kodi",
        title_ru="Kodi Media Center",
        title_en="Kodi Media Center",
        category="streaming",
        description_ru="Медиацентр Kodi.",
        description_en="Home theater software and media hub.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "com.valvesoftware.steamlink": PackageMeta(
        package_name="com.valvesoftware.steamlink",
        title_ru="Steam Link",
        title_en="Steam Link",
        category="streaming",
        description_ru="Трансляция игр с компьютера через Steam.",
        description_en="Steam game streaming client.",
        recommended_action="KEEP",
        risk_level="SAFE",
        vendor="generic"
    ),
    "com.mediatek.tvinput": PackageMeta(
        package_name="com.mediatek.tvinput",
        title_ru="MediaTek TV Input Service (HDMI & Tuner)",
        title_en="MediaTek TV Input Service",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Аппаратный драйвер входов HDMI и тюнера. Удаление сломает отображение сигнала с HDMI!",
        description_en="Hardware HDMI, AV and tuner input provider.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.haier.appmanager.dispatcher": PackageMeta(
        package_name="com.haier.appmanager.dispatcher",
        title_ru="Haier Диспетчер кнопок пульта",
        title_en="Haier Remote Hotkey Dispatcher",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Обрабатывает горячие клавиши пульта ДУ Haier. Удаление сломает кнопки пульта!",
        description_en="Handles Haier remote hotkeys and global key events.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.haier.tv.hmagicboard": PackageMeta(
        package_name="com.haier.tv.hmagicboard",
        title_ru="Haier MagicBoard (Клавиши и звук)",
        title_en="Haier MagicBoard",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Отвечает за глобальные кнопки пульта и настройки звука/экрана на ТВ Haier.",
        description_en="Global key receiver and sound/display settings on Haier TVs.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.haier.hkcfac": PackageMeta(
        package_name="com.haier.hkcfac",
        title_ru="Haier Обработчик пульта (HKCFAC)",
        title_en="Haier Remote Key Handler (HKCFAC)",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Системный обработчик клавиш пульта на ТВ Haier.",
        description_en="System global key receiver for Haier remote.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.cvte.tv.hkcfac": PackageMeta(
        package_name="com.cvte.tv.hkcfac",
        title_ru="CVTE Обработчик пульта и сервиса",
        title_en="CVTE Remote & Factory Handler",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Обработчик клавиш пульта на платах CVTE (Haier). Не удалять и не запускать!",
        description_en="Global key receiver on CVTE/Haier boards. Do not disable or launch.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.haier.bt_pair_tips": PackageMeta(
        package_name="com.haier.bt_pair_tips",
        title_ru="Haier Сопряжение Bluetooth-пульта",
        title_en="Haier Bluetooth Remote Pairing",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Необходимо для подключения и сопряжения Bluetooth-пульта ДУ Haier.",
        description_en="Required for Bluetooth voice remote pairing on Haier TVs.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.mediatek.autopair": PackageMeta(
        package_name="com.mediatek.autopair",
        title_ru="MediaTek Автосопряжение пульта",
        title_en="MediaTek Remote Auto-Pair",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Отвечает за автоматическое сопряжение Bluetooth-пульта.",
        description_en="Bluetooth remote auto-pairing service.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.telink.lt.ota": PackageMeta(
        package_name="com.telink.lt.ota",
        title_ru="Обновление BLE-пульта (Telink)",
        title_en="Telink BLE Remote Firmware",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Служба прошивки и работы Bluetooth LE пульта ДУ.",
        description_en="Telink BLE remote firmware update service.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.cltv.mal": PackageMeta(
        package_name="com.cltv.mal",
        title_ru="MediaTek / CLTV Middleware",
        title_en="MediaTek / CLTV Middleware",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Системная прослойка ТВ-модуля. Отключение приводит к циклической перезагрузке (bootloop)!",
        description_en="Core TV middleware service. Disabling causes bootloops.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.mediatek.wwtv.tvcenter": PackageMeta(
        package_name="com.mediatek.wwtv.tvcenter",
        title_ru="Live TV и входы (MediaTek)",
        title_en="Live TV & Inputs (MediaTek)",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Приложение ТВ-тюнера и переключения входов HDMI/AV.",
        description_en="Live TV tuner and HDMI/AV input switcher.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.mediatek.tv.oneworld.tvcenter": PackageMeta(
        package_name="com.mediatek.tv.oneworld.tvcenter",
        title_ru="Live TV и входы (OneWorld)",
        title_en="Live TV & Inputs (OneWorld)",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Приложение ТВ-тюнера и переключения входов HDMI на Google TV.",
        description_en="Live TV tuner and HDMI input switcher on Google TV.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.mediatek.tv.service": PackageMeta(
        package_name="com.mediatek.tv.service",
        title_ru="MediaTek TV Service",
        title_en="MediaTek TV Service",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Фоновая служба управления аппаратным ТВ-модулем MediaTek.",
        description_en="Core MediaTek TV hardware service.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.cvte.tv.at": PackageMeta(
        package_name="com.cvte.tv.at",
        title_ru="CVTE Сервисный модуль (AT)",
        title_en="CVTE Factory Service (AT)",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Заводской модуль платы CVTE. Не удалять и не запускать!",
        description_en="CVTE board factory module. Do not disable or launch.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.cvte.tv.fac.menu": PackageMeta(
        package_name="com.cvte.tv.fac.menu",
        title_ru="CVTE Заводское меню",
        title_en="CVTE Factory Menu",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Заводское сервисное меню платы CVTE. Не удалять и не запускать!",
        description_en="CVTE factory menu. Do not disable or launch.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.cvte.tv.fac.aging": PackageMeta(
        package_name="com.cvte.tv.fac.aging",
        title_ru="CVTE Заводской тест (Aging)",
        title_en="CVTE Factory Aging",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Заводской модуль платы CVTE. Не удалять и не запускать!",
        description_en="CVTE factory aging module. Do not disable or launch.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="haier"
    ),
    "com.android.tv.settings": PackageMeta(
        package_name="com.android.tv.settings",
        title_ru="Настройки Android TV",
        title_en="Android TV Settings",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Системное меню настроек Wi-Fi, звука, экрана и Bluetooth.",
        description_en="System TV settings application.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.android.bluetooth": PackageMeta(
        package_name="com.android.bluetooth",
        title_ru="Bluetooth стек",
        title_en="Bluetooth Stack",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Отвечает за работу беспроводного пульта дистанционного управления.",
        description_en="Bluetooth device connectivity service.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.android.systemui": PackageMeta(
        package_name="com.android.systemui",
        title_ru="System UI",
        title_en="System UI",
        category="safe_system",
        description_ru="КРИТИЧЕСКИ ВАЖНО: Системная оболочка, уведомления и диалоги подтверждения.",
        description_en="Status bar, navigation and system overlay.",
        recommended_action="KEEP",
        risk_level="CRITICAL",
        vendor="generic"
    ),
    "com.android.vending": PackageMeta(
        package_name="com.android.vending",
        title_ru="Google Play Маркет",
        title_en="Google Play Store",
        category="safe_system",
        description_ru="Магазин приложений для установки и обновления софта.",
        description_en="Official Google app repository.",
        recommended_action="KEEP",
        risk_level="CAUTION",
        vendor="google"
    ),
}

def clean_app_title(pkg_name: str) -> str:
    parts = pkg_name.split(".")
    filtered = [p for p in parts if p not in ["com", "google", "android", "xiaomi", "mitv", "tv", "app", "apps"]]
    if filtered:
        words = []
        for part in filtered:
            subwords = re.sub(r"([a-z])([A-Z])", r" ", part).replace("_", " ").replace("-", " ").split()
            words.extend([w.capitalize() for w in subwords])
        if words:
            return " ".join(words)
    return pkg_name

def get_package_info(pkg_name: str) -> PackageMeta:
    if pkg_name in DATABASE:
        return DATABASE[pkg_name]

    friendly_title = clean_app_title(pkg_name)

    lower = pkg_name.lower()
    if any(k in lower for k in ["xiaomi", "miui", "mitv"]):
        return PackageMeta(
            package_name=pkg_name,
            title_ru=friendly_title,
            title_en=friendly_title,
            category="vendor_bloat",
            description_ru="Компонент Xiaomi",
            description_en="Xiaomi Component",
            recommended_action="KEEP",
            risk_level="CAUTION",
            vendor="xiaomi"
        )
    elif any(k in lower for k in ["haier", "cvte"]):
        return PackageMeta(
            package_name=pkg_name,
            title_ru=friendly_title,
            title_en=friendly_title,
            category="vendor_bloat",
            description_ru="Компонент Haier / CVTE",
            description_en="Haier / CVTE Component",
            recommended_action="KEEP",
            risk_level="CAUTION",
            vendor="haier"
        )
    elif "google" in lower:
        return PackageMeta(
            package_name=pkg_name,
            title_ru=friendly_title,
            title_en=friendly_title,
            category="google_bloat",
            description_ru="Компонент Google",
            description_en="Google Component",
            recommended_action="KEEP",
            risk_level="CAUTION",
            vendor="google"
        )
    else:
        return PackageMeta(
            package_name=pkg_name,
            title_ru=friendly_title,
            title_en=friendly_title,
            category="other",
            description_ru="Пользовательское или стороннее приложение",
            description_en="User or third-party application",
            recommended_action="KEEP",
            risk_level="SAFE",
            vendor="generic"
        )
