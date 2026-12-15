# L06 · Relationships Between Classes and Polymorphism

<div dir="rtl" align="right">

## علاقات بين الـ classes والـ Polymorphism

**الفكرة:** الـ **inheritance** علاقة «ده نوع من ده» (Is-A)، وتنفع لما تكون صحيحة فعلاً. الـ **composition** والـ **aggregation** علاقتين «عنده» (Has-A)، والفرق في عمر الجزء: في الـ composition الجزء بيتشال مع صاحبه، وفي الـ aggregation يقدر يعيش من غيره. غالباً نفضّل الـ composition، لأنها بتسهّل تغيير جزء من غير ما نلمس الباقي. وبعدها: الـ **polymorphism** (نفس الـ method، بأشكال كتير)، والـ **abstraction** (نورّي الحاجة بتعمل إيه، ونخبّي إزاي)، والـ **interface** (عقد بيحدّد الـ methods اللي لازم تتنفّذ، من غير ما يقول إزاي).

**الدرس ده أفكار بس، من غير كود.** الكود بـ Python بيبدأ في الدرس الجاي.

</div>

**Idea:** **inheritance** is an "is a kind of" relationship (Is-A), and it works when that is really true. **Composition** and **aggregation** are two "has" relationships (Has-A); the difference is the part's lifetime: in composition the part goes with its owner, in aggregation it can live without it. We usually favor composition, because it makes it easier to change one part without touching the rest. Then: **polymorphism** (the same method, in many forms), **abstraction** (show what a thing does, hide how) and the **interface** (a contract that names the methods a class must provide, without saying how).

**This lesson is concepts only, no code.** Python code starts next lesson.

## Files

| File | What it is | <div dir="rtl" align="right">‏إيه ده‏</div> |
|---|---|---|
| [handout/L06_handout.pdf](handout/L06_handout.pdf) | Lesson handout (AR + EN): Lesson 5 exercise answer, brief, key terms, the «Lamma» fleet, exercise, solution, quiz (no quiz answer) | <div dir="rtl" align="right">‏ملخص الدرس (PDF)‏</div> |
| [solution/solution.md](solution/solution.md) | Exercise solution | <div dir="rtl" align="right">‏حل التمرين‏</div> |

## Lesson 5 exercise answer

The answer to Lesson 5's exercise (Om Ali · the «Order» button · the customer · the sugar stock · the shop's tables) is in [../L05-oop-approach/solution/solution.md](../L05-oop-approach/solution/solution.md) and on the first page of this lesson's handout.

<div dir="rtl" align="right">‏إجابة تمرين الدرس الخامس في <a href="../L05-oop-approach/solution/solution.md">L05-oop-approach/solution/solution.md</a>، وفي أول صفحة من ملخص الدرس ده.‏</div>

## Exercise

Pairs from everyday life and from «Lamma»: the bus and the vehicle · a book and its pages · a library and its books · an order and its items. For each pair: "is a kind of" (inheritance), composition, or aggregation? Try first, then compare with [solution/solution.md](solution/solution.md).

<div dir="rtl" align="right">‏أزواج من حاجات حوالينا ومن «لمّة»: الأتوبيس والعربية · الكتاب وصفحاته · المكتبة وكتبها · الطلب وأصنافه. حدّد العلاقة بين كل اتنين: نوع من، ولا composition، ولا aggregation؟ حاول الأول، وبعدين قارن بـ <a href="solution/solution.md">solution/solution.md</a>.‏</div>

## Quiz (answer at the start of Lesson 7)

(1) An apartment and its rooms… an apartment and its furniture: which is composition, which is aggregation? (2) A customer who orders food without knowing how it is cooked: polymorphism or abstraction? Answer in the video comments first.

<div dir="rtl" align="right">‏سؤال الدرس (الإجابة في أول الدرس السابع): 1) الشقة وأوضها… والشقة وعفشها: أنهي composition وأنهي aggregation؟ 2) الزبون اللي بيطلب الأكل من غير ما يعرف بيتطبخ إزاي… ده مثال على الـ polymorphism، ولا الـ abstraction؟ اكتب إجابتك في التعليقات الأول.‏</div>

Lesson 6 · FILE VERSION 1 · 2026-12-14
