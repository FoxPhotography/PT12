# PT Hub (PT12)

بوابة طلاب كلية العلاج الطبيعي (جامعة كفر الشيخ — دفعة **PT12**) لتنظيم الملخصات وبنوك الأسئلة التفاعلية ومحاكي لجان الشفوي والعملي في مكان واحد بدون تشتيت.

## المعمارية الجديدة (Vite + React 19 + TypeScript + Vercel)

تم إعادة بناء الموقع بالكامل إلى تطبيق **Single Page Application** معتمد كلياً على الواجهة الأمامية (Static JSON على **Vercel** بدون Backend أو Database)، باستخدام:
- **TypeScript (`strict: true`) + Vite + React Router DOM**
- **React-Bits** (`BlurText`, `CountUp`, `SpotlightCard`, `BorderGlow`, `Stack`, `Stepper`, `AnimatedList`)
- **Framer Motion (`motion/react`)** + أنماط **DesignBookmark Motion** التفاعلية
- استجابة كاملة للموبايل (جداول المقارنة تتحول تلقائياً لـ `SegmentedControl` لمنع الـ horizontal scroll) والتابلت والكمبيوتر (Bento grids + Sticky sidebar switcher)

## تشغيل وتجربة الموقع محلياً (Local Development & QA)

```bash
npm install
npm run dev        # تشغيل محلي للتعديل المباشر
npm run build      # فحص TypeScript صارم (tsc --noEmit) وبناء dist/
npm run preview    # معاينة الـ production build على http://localhost:4173
```

## إضافة صفحة امتحان أو مراجعة جديدة (في خطوتين فقط!)

1. أنشئ ملف بيانات الامتحان JSON داخل [`public/data/exams/`](public/data/exams/) مطابقاً لـ schema الموحد في [`src/types/course.ts`](src/types/course.ts) (`ExamPagePayload`).
2. سجّل الامتحان داخل مصفوفة `COURSE_CATALOG` في [`src/data/catalog.ts`](src/data/catalog.ts) — تلقائياً هيظهر في:
   - صفحة المادة والمستوى الدراسي
   - شريط التنقل الذكي بين امتحانات نفس المادة (Sibling Switcher)
   - البحث الشامل `⌘K` (عند إعادة تشغيل `python tools/migrate_pt12.py` لتحديث [`public/data/search-index.json`](public/data/search-index.json) عند الحاجة)

## ملفات المشروع الرئيسية

- [`src/data/catalog.ts`](src/data/catalog.ts) — دليل المستويات (1 → 5) والمواد والامتحانات.
- [`src/types/course.ts`](src/types/course.ts) — تعريفات TypeScript للـ MCQ و Enumerate والشفوي والكروت والجداول.
- [`src/pages/HomePage.tsx`](src/pages/HomePage.tsx) — البوابة الرئيسية + البحث السريع + بطاقة استكمال المذاكرة.
- [`src/pages/ExamPage.tsx`](src/pages/ExamPage.tsx) — واجهة الامتحانات والملخصات ومحاكاة الشفوي وكروت الفلاش.
- [`vercel.json`](vercel.json) — إعدادات Vite + SPA rewrites + التحويلات الدائمة للروابط القديمة.
