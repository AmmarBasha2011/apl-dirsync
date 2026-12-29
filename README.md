Last updated: 2026-12-06

# مكتبة dirsync للغة APL

مكتبة dirsync للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dirsync`.

## التثبيت

```
عمار مكتبة تحميل dirsync
```

أو من داخل مشروعك:

```apl
استورد dirsync
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dirsync`، فلازم تكون متسطبة:

```
pip install dirsync
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 15، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديرسينك_خيارات_ارج_بارسير` | `dirsync.options.ArgParser` | دالة |
| `ديرسينك_خيارات_ارج_بارسير_بارس_ارجس` | `dirsync.options.ArgParser.parse_args` | دالة |
| `ديرسينك_خيارات_ارج_بارسير_حمّل_كفج` | `dirsync.options.ArgParser.load_cfg` | دالة |
| `ديرسينك_سينسير_DCMP` | `dirsync.syncer.DCMP` | دالة |
| `ديرسينك_سينسير_سينسير` | `dirsync.syncer.Syncer` | دالة |
| `ديرسينك_سينسير_سينسير_تزامن` | `dirsync.syncer.Syncer.sync` | دالة |
| `ديرسينك_سينسير_سينسير_حدّث` | `dirsync.syncer.Syncer.update` | دالة |
| `ديرسينك_سينسير_سينسير_دو_ورك` | `dirsync.syncer.Syncer.do_work` | دالة |
| `ديرسينك_سينسير_سينسير_ديف` | `dirsync.syncer.Syncer.diff` | دالة |
| `ديرسينك_سينسير_سينسير_ريبورت` | `dirsync.syncer.Syncer.report` | دالة |
| `ديرسينك_سينسير_سينسير_سجل` | `dirsync.syncer.Syncer.log` | دالة |
| `ديرسينك_شغّل_تزامن` | `dirsync.run.sync` | دالة |
| `ديرسينك_شغّل_فروم_كمدلين` | `dirsync.run.from_cmdline` | دالة |
| `ديرسينك_فيرسيون_جلب_جيت_تشجسيت` | `dirsync.version.get_git_chgset` | دالة |
| `ديرسينك_فيرسيون_جلب_فيرسيون` | `dirsync.version.get_version` | دالة |
| `ديرسينك_خيارات_USER_CFG_FILE` | `dirsync.options.USER_CFG_FILE` | ثابت |
| `ديرسينك_خيارات_افتراضي_USER_CFG` | `dirsync.options.DEFAULT_USER_CFG` | ثابت |
