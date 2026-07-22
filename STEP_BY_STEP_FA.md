# 🎯 راهنمای تصویری قدم‌به‌قدم — از صفر تا انتشار

---

## 📌 مرحله ۱: تنظیم مشخصات سازنده (۱۵ دقیقه)

باید ۴ تا فایل رو تغییر بدی. من دقیقاً می‌گم کدوم خط رو چی کنی.

### 📁 فایل ۱: `capacitor.config.ts`

**مسیر:** پوشه اصلی پروژه → فایل `capacitor.config.ts`

**چطور باز کنم؟**
- روش ۱: **راست کلیک** → **Open with** → **Notepad** (نت‌پد ویندوز)
- روش ۲ (بهتر): با **VS Code** باز کن

**پیدا کن این خط‌ها:**
```typescript
appId: "com.kurdistan.travel",
appName: "Kurdistan Travel",
```

**تغییرش بده به:**
```typescript
appId: "com.YOURNAME.kurdistantravel",   // اسم لاتین خودت
appName: "گەشتیاری کوردستان",             // هر اسمی می‌خوای
```

**مثال واقعی (اگه اسمت احمد است):**
```typescript
appId: "com.ahmadi.kurdistantravel",
appName: "کوردستان تراول",
```

**ذخیره:** `Ctrl+S`

---

### 📁 فایل ۲: `public/about.json`

**مسیر:** پوشه `public` → فایل `about.json`

**همه محتوا رو پاک کن و این رو بذار (با اطلاعات خودت):**

```json
{
  "app": {
    "name": "Kurdistan Travel",
    "nameKu": "گەشتیاری کوردستان",
    "nameFa": "گردشگری کردستان",
    "version": "1.0.0",
    "buildNumber": 1,
    "releaseDate": "2026-01-01"
  },
  "developer": {
    "name": "اسم کامل خودت",
    "nameEn": "Your Full Name",
    "email": "your.email@gmail.com",
    "website": "https://your-site.com",
    "phone": "+98 912 345 6789",
    "address": "تهران، ایران"
  },
  "publisher": {
    "name": "اسم شرکت یا خودت",
    "type": "Individual",
    "country": "Iran"
  },
  "copyright": {
    "year": "2026",
    "holder": "اسم خودت",
    "notice": "© 2026 اسم خودت. کلیه حقوق محفوظ است."
  },
  "support": {
    "email": "support@your-site.com",
    "telegram": "@your_telegram",
    "instagram": "@your_instagram"
  }
}
```

**ذخیره:** `Ctrl+S`

---

### 📁 فایل ۳: `public/manifest.json`

**پیدا کن:**
```json
"author": "YOUR NAME",
"publisher": "YOUR NAME"
```

**تغییر بده به:**
```json
"author": "اسم خودت",
"publisher": "اسم خودت"
```

**ذخیره:** `Ctrl+S`

---

### 📁 فایل ۴: `src/App.tsx`

با VS Code باز کن (بهتره).

**Ctrl+F** بزن و جستجو کن: `YOUR NAME`

پیدا می‌کنی این خط:
```tsx
<span className="font-semibold">YOUR NAME</span>
```

**تغییرش بده به:**
```tsx
<span className="font-semibold">احمد محمدی</span>
```

**همینطور دنبال `you@email.com` بگرد و عوضش کن:**
```tsx
<span className="font-semibold text-[var(--brand)]">ahmad@gmail.com</span>
```

**ذخیره:** `Ctrl+S`

---

### ✅ تست تغییرات

توی PowerShell (تو پوشه پروژه) بزن:
```powershell
npm run dev
```

مرورگر رو باز کن → `http://localhost:5173` → برو به **Profile → Settings → About**

باید اسم و ایمیل خودت رو ببینی! 🎉

با `Ctrl+C` اپ رو ببند.

---

## 📌 مرحله ۲: نصب Android Studio (۳۰ دقیقه)

### قدم ۱: نصب

1. دابل کلیک روی فایل: **`android-studio-quail1-patch2-windows.exe`** (تو پوشه Users\ss)
2. **Next → Next → Install**
3. صبر کن نصب تموم بشه (~۱۵ دقیقه)

### قدم ۲: راه‌اندازی اول

1. Android Studio باز کن
2. اگه پرسید Import Settings → **Do not import**
3. **Standard** setup رو انتخاب کن
4. **Next → Accept همه license‌ها → Finish**
5. ⏳ **صبر کن ۱۵-۳۰ دقیقه** تا SDK دانلود شه (~۳ گیگ)

بعد نصب، **صفحه اصلی Android Studio** باز می‌شه.

**ببندش** فعلاً — بعد از Capacitor خودمون بازش می‌کنیم.

---

## 📌 مرحله ۳: نصب Capacitor (۵ دقیقه)

توی PowerShell (تو پوشه پروژه) بزن:

```powershell
npm install @capacitor/core @capacitor/cli @capacitor/android
```

صبر کن... حدود ۱-۲ دقیقه ✅

---

## 📌 مرحله ۴: بیلد و اضافه کردن اندروید (۵ دقیقه)

### قدم ۱: بیلد نهایی
```powershell
npm run build
```

باید ببینی:
```
✓ built in x.xxs
dist/index.html
```

### قدم ۲: اضافه کردن اندروید (فقط بار اول)
```powershell
npx cap add android
```

باید ببینی:
```
✔ add in xxx.xxms
✔ copy android in xxx.xxms
```

### قدم ۳: همگام‌سازی
```powershell
npx cap sync
```

باید ببینی:
```
✔ Sync finished in xs
```

### قدم ۴: باز کردن در Android Studio
```powershell
npx cap open android
```

Android Studio باز میشه با پروژه اپت! 🎉

⏳ **صبر کن ۵-۱۵ دقیقه** — پایین راست می‌بینی:
```
Gradle sync in progress...
```

وقتی تموم شد، پایین راست میشه: **✅ Ready**

---

## 📌 مرحله ۵: ساخت Keystore و APK (۱۰ دقیقه)

### قدم ۱: شروع بیلد

توی Android Studio:
1. از منوی بالا: **Build → Generate Signed Bundle / APK...**
2. انتخاب: **APK**  (برای مایکت/بازار)
3. کلیک: **Next**

### قدم ۲: ساخت Keystore جدید

الان یه پنجره باز میشه با فیلد `Key store path`. کلیک روی **Create new...**

**همه فیلدها رو پر کن:**

| فیلد | چی بنویس |
|------|----------|
| **Key store path** | کلیک روی دکمه پوشه، برو به `D:\`، اسم بذار `kurdistan-key.jks` |
| **Password** | یه رمز قوی (مثلاً: `Kurd@2026Strong!`) — **یادداشت کن!** |
| **Confirm** | همون رمز بالا |
| **Alias** | `kurdistan-key` |
| **Password (Key)** | همون رمز بالا |
| **Confirm** | همون رمز بالا |
| **Validity (years)** | `50` |
| **First and Last Name** | `Ahmad Mohammadi` (لاتین) |
| **Organizational Unit** | `Development` |
| **Organization** | `Personal` (یا اسم شرکتت) |
| **City or Locality** | `Tehran` |
| **State or Province** | `Tehran` |
| **Country Code (XX)** | `IR` |

کلیک **OK**

### قدم ۳: امضای APK

الان پنجره قبلی می‌بینی که فیلدها پر شدن. کلیک **Next**.

**در پنجره جدید:**
- **Destination Folder**: پیش‌فرض بذار
- **Build Variants**: انتخاب **release** ✅
- **Signature Versions**: هر دو **V1** و **V2** رو تیک بزن ✅

کلیک **Finish**

⏳ صبر کن ۳-۵ دقیقه...

پایین راست پیغام سبز میاد:
```
✅ APK(s) generated successfully
```

روش کلیک کن → **locate** → پوشه باز می‌شه که فایل **`app-release.apk`** توش هست! 🎉

---

## 📌 مرحله ۶: تست APK روی گوشی (۵ دقیقه)

### قدم ۱: فایل APK رو به گوشی منتقل کن
- کابل USB وصل کن
- APK رو به گوشی کپی کن (مثلاً پوشه Downloads)

### قدم ۲: نصب
- توی گوشی، فایل APK رو باز کن
- ممکنه بگه "Install from unknown sources" → **Allow**
- نصب کن
- اپت نصب شد! 🎉

---

## 📌 مرحله ۷: انتشار در فروشگاه‌ها

### 🇮🇷 مایکت (ساده‌ترین - رایگان)

**ثبت‌نام:**
1. برو به: **https://developer.myket.ir**
2. کلیک **ثبت‌نام**
3. با ایمیل و موبایل ثبت‌نام کن
4. وارد پنل شو

**افزودن اپ:**
1. کلیک **+ افزودن برنامه**
2. فایل **`app-release.apk`** رو آپلود کن
3. پر کن:
   - **نام برنامه**: گەشتیاری کوردستان
   - **توضیح کوتاه**: راهنمای جامع سفر به شهرهای کردنشین ۴ کشور
   - **توضیح کامل**: (متن آماده در فایل PUBLISH_GUIDE.md)
   - **دسته**: سفر و مکان‌ها
   - **گرافیک آیکون**: از پوشه `public/icon-512.png` استفاده کن
   - **اسکرین‌شات** (حداقل ۳ تا): از گوشیت بگیر
4. کلیک **ارسال برای بررسی**
5. ✅ ۱-۳ روز صبر کن

---

### 🇮🇷 کافه بازار (رایگان)

**ثبت‌نام:**
1. برو به: **https://pishkhan.cafebazaar.ir**
2. ثبت‌نام کن
3. احراز هویت با کد ملی + عکس کارت ملی
4. صبر کن تأیید بشه (~۱ روز)

**افزودن اپ:**
1. کلیک **افزودن برنامه**
2. فایل APK رو آپلود کن
3. مثل مایکت پر کن
4. **دسته**: سفر و ترابری
5. کلیک **ارسال**
6. ✅ ۱-۵ روز صبر کن

---

### 🌍 گوگل پلی (نیاز به $25 و VPN)

**ثبت‌نام:**
1. برو به: **https://play.google.com/console**
2. با جیمیل وارد شو
3. **$25 پرداخت** با کارت بین‌المللی (یک بار برای همیشه)

**افزودن اپ:**
1. **Create app**
2. آپلود فایل **AAB** (نه APK — دوباره Build کن ولی این‌بار Android App Bundle)
3. تکمیل Store Listing
4. **Privacy Policy** لازمه (بعداً می‌سازیم)
5. ارسال
6. ✅ ۲-۷ روز صبر کن

---

## 🎨 چیزهایی که باید آماده کنی

### آیکون (آماده‌ست ✅)
`public/icon-512.png` — ۵۱۲×۵۱۲

### اسکرین‌شات (باید بگیری)

**از گوشیت اسکرین‌شات بگیر:**
- Power + Volume Down همزمان
- یا از منوی سریع

**حداقل ۳ اسکرین بگیر:**
1. صفحه اصلی با شهرها
2. جزئیات یه شهر (مثلاً هەولێر)
3. نقشه با پین‌ها
4. صفحه AI Guide (اختیاری)
5. صفحه هتل‌ها (اختیاری)

**ابعاد پیشنهادی**: 1080×1920 پیکسل (استاندارد گوشی)

### Feature Graphic (فقط Play Store)
- ابعاد: 1024×500 پیکسل
- می‌تونی با **Canva** بسازی (رایگان): canva.com

---

## 📋 خلاصه دستورات

```powershell
# ═══ مرحله ۱ - بار اول
npm install
npm install @capacitor/core @capacitor/cli @capacitor/android

# ═══ مرحله ۲ - هر بار که کد تغییر می‌دی
npm run build
npx cap sync
npx cap open android
# → Build → Generate Signed APK

# ═══ برای تست در مرورگر
npm run dev
# → http://localhost:5173
```

---

## ⚠️ چند نکته مهم

1. **Keystore رو گم نکن!** بدون این نمی‌تونی اپ رو آپدیت کنی.
2. **رمز Keystore** رو یادداشت کن.
3. **Package ID (`appId`)** بعد از انتشار قابل تغییر نیست.
4. برای هر نسخه جدید، `versionCode` و `versionName` رو زیاد کن در فایل `android/app/build.gradle`.
5. برای انتشار در Play Store، **Privacy Policy** الزامیه.

---

## 🆘 خطاهای رایج

### خطا: `Gradle sync failed`
راه‌حل: در Android Studio → **File → Sync Project with Gradle Files**

### خطا: `SDK location not found`
راه‌حل: در Android Studio → **File → Project Structure → SDK Location** → مسیر SDK رو انتخاب کن

### خطا: `Java not found`
راه‌حل: Android Studio → **File → Settings → Build → Gradle → Gradle JDK** → JBR رو انتخاب کن

---

**موفق باشی! 🎉☀️**
