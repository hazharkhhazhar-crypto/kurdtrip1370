# 🚀 راهنمای کامل ساخت و انتشار Kurdistan Travel
## (به فارسی و ساده)

---

## 📋 چک‌لیست کلی

- [ ] مرحله ۱: نصب نرم‌افزارها
- [ ] مرحله ۲: تنظیم مشخصات سازنده
- [ ] مرحله ۳: ساخت اپ روی کامپیوتر
- [ ] مرحله ۴: ساخت فایل APK
- [ ] مرحله ۵: انتشار در فروشگاه

---

## 🔧 مرحله ۱: نصب نرم‌افزارها

### ۱.۱ - Node.js (اجباری)
- 🔗 برو به: **https://nodejs.org**
- روی دکمه **سبز (LTS)** کلیک کن
- فایل رو نصب کن (Next → Next → Install)
- تست: توی Command Prompt بنویس `node --version`
- باید نشون بده: `v20.x.x` ✅

### ۱.۲ - Android Studio (برای APK)
- 🔗 برو به: **https://developer.android.com/studio**
- دانلود کن (~۱ گیگ) و نصب کن
- بار اول که باز می‌شه ~۱۵ دقیقه صبر کن تا SDK دانلود شه
- ✅ توصیه: Java JDK رو خودش نصب می‌کنه، جدا نصب نکن

### ۱.۳ - Git (اختیاری ولی مفید)
- 🔗 https://git-scm.com/downloads

---

## 👤 مرحله ۲: تنظیم مشخصات سازنده و کپی‌رایت

قبل از هر کاری، این ۴ فایل رو باز کن و مشخصات خودت رو بذار:

### 📄 فایل ۱: `capacitor.config.ts`

الان اینجوریه:
```typescript
appId: "com.kurdistan.travel",
appName: "Kurdistan Travel",
```

**عوضش کن به:**
```typescript
appId: "com.YOURNAME.kurdistantravel",   // مثلاً com.mohammadi.kurdistantravel
appName: "گەشتیاری کوردستان",             // نام دلخواه به هر زبانی
```

⚠️ **خیلی مهم:** `appId` باید:
- یکتا باشه (کسی دیگه ازش استفاده نکرده باشه)
- بعد انتشار در فروشگاه **دیگه قابل تغییر نیست**
- فرمت: `com.نام‌خودت.اسم‌اپ`

### 📄 فایل ۲: `public/about.json`

این فایل رو باز کن و مشخصاتت رو پر کن:
```json
{
  "developer": {
    "name": "احمد محمدی",              ← نام خودت
    "email": "ahmad@example.com",       ← ایمیلت
    "website": "https://ahmad.com",     ← سایت (اگه داری)
    "phone": "+98 912 345 6789",        ← موبایل
    "address": "تهران، ایران"          ← آدرس
  },
  "copyright": {
    "year": "2026",
    "holder": "احمد محمدی",             ← اسم خودت
    "notice": "© 2026 احمد محمدی. کلیه حقوق محفوظ است."
  },
  "support": {
    "email": "support@ahmad.com",
    "telegram": "@ahmad_support",
    "instagram": "@ahmad_official"
  }
}
```

### 📄 فایل ۳: `src/App.tsx`

**Ctrl+F** بزن و پیدا کن `YOUR NAME` و `you@email.com`:

```tsx
<span className="font-semibold">YOUR NAME</span>       ← اسم خودت
<span className="font-semibold text-[var(--brand)]">you@email.com</span>  ← ایمیلت
```

### 📄 فایل ۴: `public/manifest.json`

```json
"author": "YOUR NAME",         ← اسمت
"publisher": "YOUR NAME"       ← اسمت (یا شرکتت)
```

---

## 💻 مرحله ۳: ساخت اپ روی کامپیوتر

### گام ۱: پوشه پروژه رو باز کن

**ویندوز:**
1. برو داخل پوشه پروژه (مثلاً `C:\kurdistan-app`)
2. در نوار آدرس بالای پنجره بنویس `cmd` و اینتر بزن
3. Command Prompt توی همون پوشه باز می‌شه ✅

**مک/لینوکس:**
1. Terminal باز کن
2. بنویس `cd` سپس مسیر پوشه رو Drag & Drop کن
3. اینتر بزن

### گام ۲: نصب پکیج‌ها (فقط بار اول)

```bash
npm install
```
⏱️ ۲-۳ دقیقه طول می‌کشه. صبر کن.

### گام ۳: تست اپ توی مرورگر

```bash
npm run dev
```

پیام می‌ده:
```
  ➜  Local:   http://localhost:5173/
```

مرورگرت رو باز کن و برو `http://localhost:5173` ← **اپت زندست!** 🎉

برای بستن: در Terminal بزن `Ctrl+C`

---

## 📱 مرحله ۴: ساخت فایل APK

### گام ۱: نصب Capacitor (فقط بار اول)

```bash
npm install @capacitor/core @capacitor/cli @capacitor/android
```

### گام ۲: بیلد نسخه نهایی

```bash
npm run build
```
فایل خروجی در پوشه `dist/` ساخته می‌شه.

### گام ۳: اضافه کردن پروژه اندروید (فقط بار اول)

```bash
npx cap add android
```

### گام ۴: همگام‌سازی

```bash
npx cap sync
```

### گام ۵: باز کردن در Android Studio

```bash
npx cap open android
```

Android Studio باز می‌شه → **صبر کن ۵-۱۵ دقیقه** تا Gradle Sync تموم شه (پایین راست نوار سبز می‌بینی).

---

## 🔐 مرحله ۴.۵: ساخت Keystore و امضای اپ

**در Android Studio:**

1. از منوی بالا: **Build → Generate Signed Bundle / APK**
2. انتخاب کن: **APK** (برای مایکت/بازار) یا **Android App Bundle** (برای Play Store)
3. کلیک **Next**
4. کلیک **Create new...** (برای ساخت Keystore جدید)

### فرم Keystore رو پر کن:

| فیلد | مثال |
|------|------|
| **Key store path** | `C:\my-keystore\kurdistan.jks` |
| **Password** | یک رمز قوی (یادت نره!) |
| **Alias** | `kurdistan-key` |
| **Key Password** | همون رمز بالا |
| **Validity (years)** | `50` |
| **First and Last Name** | `احمد محمدی` |
| **Organization Unit** | `Development` |
| **Organization** | `اسم شرکتت یا Self` |
| **City** | `تهران` |
| **State** | `تهران` |
| **Country Code** | `IR` (یا IQ/TR/SY) |

⚠️ **خیلی خیلی مهم:**
- فایل Keystore رو **یک کپی امن** نگه دار (Google Drive، USB، ...)
- رمزها رو گم نکن!
- **بدون این فایل نمی‌تونی اپ رو آپدیت کنی** — عملاً باید اپ رو دوباره منتشر کنی

### ادامه:
5. کلیک **OK**
6. **Build variants: release** ✅
7. **Signature versions: V1 و V2 هر دو تیک بزن** ✅
8. کلیک **Finish**

⏱️ ۲-۵ دقیقه صبر کن. پایین راست پیغام سبز میاد:
> ✅ APK generated successfully

روش کلیک کن → **locate** → فایل APK باز میشه در:
```
android/app/release/app-release.apk
```

**این فایل رو در فروشگاه‌ها آپلود کن!** 🎉

---

## 🏪 مرحله ۵: انتشار در فروشگاه‌ها

### 🇮🇷 مایکت (Myket) - رایگان
1. برو به: **https://developer.myket.ir**
2. ثبت‌نام کن (رایگان)
3. کلیک **افزودن برنامه**
4. فایل APK رو آپلود کن
5. پر کن:
   - نام فارسی: **گەشتیاری کوردستان**
   - توضیح کوتاه: **راهنمای جامع سفر به شهرهای کردنشین ۴ کشور**
   - دسته: **سفر و مکان‌ها**
   - آیکون 512×512 (از `public/icon-512.png`)
   - حداقل ۳ اسکرین‌شات (از گوشیت بگیر)
6. کلیک **ارسال برای بررسی**
7. ۱-۳ روز صبر کن ✅

### 🇮🇷 کافه بازار (Cafe Bazaar) - رایگان
1. برو به: **https://pishkhan.cafebazaar.ir**
2. ثبت‌نام + احراز هویت با کد ملی
3. **افزودن برنامه جدید**
4. مثل مایکت پر کن
5. دسته: **سفر و ترابری**
6. ۱-۵ روز صبر کن ✅

### 🌍 گوگل پلی (Play Store) - $25 یک‌بار
1. برو به: **https://play.google.com/console**
2. پرداخت $25 (یک بار برای همیشه)
3. **Create app**
4. آپلود فایل **AAB** (نه APK — از Android Studio همون مسیر ولی Android App Bundle انتخاب کن)
5. تکمیل Store Listing
6. **Privacy Policy** لازمه (بعد می‌سازم برات)
7. ۲-۷ روز صبر کن ✅

---

## ❓ سوالات متداول

### سوال: بعد از تغییر اطلاعات، دوباره چه دستوراتی بزنم؟
```bash
npm run build      # هر بار که کد رو تغییر می‌دی
npx cap sync       # همگام‌سازی با اندروید
# بعد Android Studio → Build → Generate Signed APK
```

### سوال: برای نسخه جدید (Update) چیکار کنم؟
1. در `capacitor.config.ts` **appId** رو **تغییر نده!**
2. در `android/app/build.gradle` عدد `versionCode` رو یکی زیاد کن (مثلاً 1→2)
3. `versionName` رو زیاد کن (مثلاً 1.0.0 → 1.0.1)
4. با **همون Keystore قبلی** APK جدید بساز
5. در فروشگاه به‌روزرسانی کن

### سوال: خطا می‌دم چیکار کنم؟
- **`npm install` خطا داد؟** → از VPN استفاده کن (تحریم)
- **Gradle Sync طول کشید؟** → صبر کن، ۱۵ دقیقه هم عادیه
- **Java نصب نیست؟** → Android Studio → File → Project Structure → SDK Location → Gradle Settings → JDK رو انتخاب کن
- **VPN نداری؟** → NPM registry رو تغییر بده:
  ```bash
  npm config set registry https://registry.npmmirror.com
  ```

---

## 📞 خلاصه دستورات

```bash
# اولین بار
npm install
npm install @capacitor/core @capacitor/cli @capacitor/android
npm run build
npx cap add android
npx cap sync
npx cap open android
# → Android Studio → Build → Generate Signed APK

# دفعات بعد (بعد تغییر کد)
npm run build
npx cap sync
# → Android Studio → Build → Generate Signed APK
```

---

## ✅ چک‌لیست نهایی قبل از انتشار

- [ ] `capacitor.config.ts` → appId عوض شد
- [ ] `public/about.json` → مشخصات خودت پر شد
- [ ] `src/App.tsx` → YOUR NAME عوض شد
- [ ] Keystore ساختی و کپی امن گرفتی
- [ ] APK رو تست کردی روی گوشی
- [ ] آیکون 512×512 آماده‌ست
- [ ] حداقل ۳ اسکرین‌شات گرفتی
- [ ] توضیحات فارسی و انگلیسی نوشتی
- [ ] Privacy Policy آماده‌ست (برای Play Store)

**موفق باشی! 🎉☀️**
