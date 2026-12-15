# Insitu redesign showcase

عرض لإعادة تصميم الموقع العام لـ Insitu. مشروع مستقل. لا يستخدم مستودع الأداة الأصلي ولا يعدّله.

A design demo of the public InSitu site at <https://insitu-web-tawny.vercel.app>. This repository is separate from the product. It does not depend on the original codebase.

بُني باتباع مهارة [pro-web-design](https://github.com/Tegnh/skill_like_agent_tool_web): عربي أول واتجاه من اليمين، خلفية محايدة، لون واحد، لقطات حقيقية من الأداة، ومن دون أرقام أو شهادات مخترعة. ملف المهارة غير منسوخ داخل هذا المشروع.

Built by following the [pro-web-design](https://github.com/Tegnh/skill_like_agent_tool_web) skill: Arabic-first RTL, a neutral background, one accent, real screenshots of the live tool, and no invented numbers or testimonials. The skill itself is not copied into this project.

## الصفحات / Pages

- `index.html` — صفحة العرض: محتوى الصفحات العامة (الرئيسية، `/about`، وضع الصور) بصياغة مختصرة حيث أمكن.
- `notes.html` — قبل التصميم وبعده، والقواعد التي طُبّقت.

- `index.html` — the redesign. Copy comes from the public home, `/about`, and image mode, tightened only where the meaning stays the same.
- `notes.html` — before and after, and which skill rules were applied.

الأزرار التي تفتح الأداة تذهب إلى الموقع الأصلي:

Buttons that open the tool go to the live original:

- الجداول / tables: <https://insitu-web-tawny.vercel.app/>
- الصور / images: <https://insitu-web-tawny.vercel.app/images>
- الشرح والمقطع / about and the silent film: <https://insitu-web-tawny.vercel.app/about>

## النشر / Deploy

العرض المباشر: <https://tegnh.github.io/skill_like_agent_tool_web/>

Live showcase: <https://tegnh.github.io/skill_like_agent_tool_web/>

الروابط الداخلية نسبية (`notes.html` و`./` وملفات `css/` و`js/` و`fonts/` و`assets/`) لأن GitHub Pages لا يوفّر العناوين النظيفة، والموقع يُنشر تحت مسار المستودع.

Internal links are relative (`notes.html`, `./`, and the `css/`, `js/`, `fonts/`, and `assets/` files) because GitHub Pages has no clean URLs and the site is served under the repository path.

ملفات ثابتة. على Vercel اربط المستودع بلا أمر بناء؛ الجذر هو مجلد المشروع. `vercel.json` يفعّل العناوين النظيفة، فيعمل `/notes` إلى جانب `notes.html`.

Static files. On Vercel, import the repository with no build command. `vercel.json` turns on clean URLs, so `/notes` works as well as `notes.html`.

## الخط / Font

`IBM Plex Sans Arabic` و`IBM Plex Mono` مرخّصان برخصة [SIL Open Font License](fonts/OFL.txt). الملفات في `fonts/` هي المجموعات العربية واللاتينية المستخدمة في الصفحة فقط.

IBM Plex Sans Arabic and IBM Plex Mono are under the [SIL Open Font License](fonts/OFL.txt). The files in `fonts/` are only the Arabic and Latin subsets this site uses.

## ما لم يُنسخ / What was not added

لا مستخدمون، ولا شركاء، ولا اقتباسات، ولا أسعار. أسطر السجلّ القصيرة في الخطوات منقولة من صفحة الشرح كشكل للأثر، ومكتوب بجانبها أنها ليست نتيجة قياس على هذه الصفحة.

No user counts, partners, quotes, or prices. The short log lines under the four steps are the examples from the original about page, and the page says they are not a measurement from this demo.
