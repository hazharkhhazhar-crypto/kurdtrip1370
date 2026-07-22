# 🌟 Kurdistan Travel App — کوردستان تراول

## 📛 اطلاعات پروژه

| مورد | مقدار |
|------|-------|
| **نام پروژه** | `kurdistan-travel` |
| **نام اپ** | کوردستان تراول |
| **Package ID** | `com.hazhar.kurdtravel` |
| **نسخه** | 1.0.0 |
| **زبان‌ها** | کردی، فارسی، انگلیسی، عربی، ترکی |
| **تعداد شهرها** | 98+ شهر کردنشین |

---

## 📂 اسم پوشه اصلی

**پوشه اصلی که باید داشته باشی:**
```
kurdistan-travel
```

**مسیر پیشنهادی روی کامپیوترت:**
```
D:\kurdistan-travel\
```

---

## 📋 فایل‌های موجود در پوشه پروژه

بعد از دانلود و اکسترکت، باید این فایل‌ها رو ببینی:

### 📁 پوشه‌ها:
```
📁 src/                  ← کدهای اپ
   📁 data/
      📄 cities.ts       ← اطلاعات ۹۸ شهر
   📄 App.tsx           ← اپ اصلی
   📄 context.tsx
   📄 i18n.ts           ← ترجمه‌ها
   📄 icons.tsx
   📄 index.css
   📄 main.tsx
   📄 services.ts
📁 public/               ← فایل‌های عمومی
   📄 about.json        ← مشخصات سازنده
   📄 icon-512.png      ← آیکون اپ
   📄 manifest.json     ← PWA
   📄 sw.js             ← Service Worker
```

### 📄 فایل‌های ریشه:
```
📄 package.json           ← وابستگی‌ها
📄 index.html            ← فایل اصلی
📄 capacitor.config.ts   ← تنظیمات اپ موبایل (Package ID)
📄 vite.config.ts        ← تنظیمات بیلد
📄 tsconfig.json         ← تنظیمات TypeScript
📄 README.md             ← این فایل
```

### 📚 راهنماها:
```
📄 STEP_BY_STEP_FA.md    ← راهنمای فارسی قدم‌به‌قدم
📄 SETUP_GUIDE_FA.md     ← راهنمای نصب
📄 PUBLISH_GUIDE.md      ← راهنمای انتشار
📄 MY_INFO_TEMPLATE.md   ← قالب مشخصات سازنده
```

---

## 🚀 شروع کار — فقط ۴ دستور

### ۱️⃣ برو داخل پوشه پروژه:
```powershell
cd D:\kurdistan-travel
```

### ۲️⃣ نصب پکیج‌ها (بار اول - ۳ دقیقه):
```powershell
npm install
```

### ۳️⃣ تست در مرورگر:
```powershell
npm run dev
```
→ باز کن: **http://localhost:5173**

### ۴️⃣ بیلد نهایی:
```powershell
npm run build
```

---

## 📱 ساخت APK برای اندروید

### پیش‌نیازها:
- **Node.js** نصب باشه ✅
- **Android Studio** نصب باشه ✅

### دستورات (فقط بار اول):
```powershell
npm install @capacitor/core @capacitor/cli @capacitor/android
npm run build
npx cap add android
npx cap sync
npx cap open android
```

### در Android Studio:
1. **Build → Generate Signed Bundle / APK**
2. انتخاب **APK**
3. **Create new...** برای Keystore جدید
4. **Next → release → Finish**
5. فایل APK آماده در: `android\app\release\app-release.apk`

**راهنمای کامل:** فایل `STEP_BY_STEP_FA.md` رو ببین.

---

## ✏️ برای تغییر اطلاعات سازنده

فایل‌های زیر رو با اطلاعات خودت پر کن:

### `capacitor.config.ts` (اطلاعات اپ)
```typescript
appId: "com.hazhar.kurdtravel",     // ← شناسه یکتا
appName: "کوردستان تراول",           // ← نام اپ
```

### `public/about.json` (مشخصات سازنده)
```json
{
  "developer": {
    "name": "هەژار",
    "email": "your@email.com",
    "phone": "+98 XXX XXX XXXX"
  }
}
```

### `public/manifest.json` (تنظیمات PWA)
```json
"author": "هەژار",
"publisher": "هەژار"
```

---

## 🎯 ویژگی‌های اپ

- ✅ ۹۸ شهر کردنشین در ۴ کشور
- ✅ ۲۹۴ هتل + ۲۹۴ رستوران
- ✅ ۵ زبان (RTL/LTR خودکار)
- ✅ نقشه واقعی با Leaflet
- ✅ آب و هوای زنده (Open-Meteo API)
- ✅ راهنمای هوش مصنوعی
- ✅ برنامه‌ریز سفر
- ✅ مبدل ارز (6 ارز)
- ✅ سیستم علاقه‌مندی و نظرات
- ✅ کار در حالت آفلاین (PWA)
- ✅ آماده انتشار در Play Store، مایکت، بازار

---

## 📞 مشخصات فعلی

- **Developer:** هەژار
- **Package ID:** `com.hazhar.kurdtravel`
- **App Name:** کوردستان تراول
- **Copyright:** © 2026 Hazhar. All rights reserved.

---

**موفق باشی! ☀️**
