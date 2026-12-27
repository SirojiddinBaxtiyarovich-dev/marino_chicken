# TZ: tovuq go‘shti onlayn do‘koni
## 1. Maqsad
Bitta do‘kon, bir nechta filial. Sodda, Uzum Market uslubidagi, avval telefonga mos sayt.
Stack: Django, PostgreSQL, HTMX, Tailwind v4 (build). Til: o‘zbekcha.
## 2. Rollar
- Mijoz: telefon raqami va Telegram bot kodi bilan kiradi (taklif).
- Filial xodimi: faqat o‘z filiali buyurtmalari va qoldig‘i.
- Admin: filial, mahsulot, narx, xodimlar (Django admin).
## 3. Modellar
- Branch: name, address, lat, lng, is_active
- Product: name, image, unit (kg | pack), price, is_active
- Stock: branch, product, quantity (unique: branch + product)
- Order: user, branch, type (delivery | pickup), lat, lng, address, delivery_fee, payment_time (before | after), payment_method (click | payme | cash | card), estimated_total, final_total, paid_amount, status
- OrderItem: order, product, price (buyurtma paytidagi), ordered_qty, actual_qty
## 4. Qoidalar
- kg mahsulot: minimum 0,5 kg, qadam 0,5. Qadoq: butun son.
- Yetkazish: km = haversine × K (K = 1,3, sozlamada). narx = ceil(max(0, km − 2)) × 5000 so‘m. Serverda hisoblanadi.
- Kg buyurtmada to‘lov: tortilgach (Click, Payme yoki qabulda) yoki oldindan. Farq = final_total − paid_amount; xodim qo‘lda hal qiladi, panel farqni ko‘rsatadi.
- Holatlar: new → weighed → on_way yoki ready → done; cancelled.
- Qoldiq tranzaksiya va select_for_update bilan kamayadi, bekor bo‘lsa qaytadi.
## 5. Sahifalar va URL nomlari
- catalog (/): filial tanlash, qidiruv, mahsulotlar
- cart_add (POST, HTMX): savat sonini qaytaradi
- cart (/cart/), cart_remove (POST)
- checkout (/checkout/): olish usuli, joylashuv, to‘lov
- panel (/panel/), panel_weigh (POST), panel_status (POST)
- Qo‘shimcha (shablonsiz): login, buyurtmalarim, Click/Payme callback
## 6. Integratsiyalar
Telegram: yangi buyurtma filial chatiga. Click/Payme: imzo tekshiriladi, callback takror kelsa ikki marta yozilmaydi.
## 7. Talablar
WebP rasm, lazy loading, pagination, select_related, CSRF, filial bo‘yicha ruxsat tekshiruvi.
## 8. Bosqichlar
1) modellar 2) katalog va savat 3) buyurtma 4) panel va Telegram 5) Click/Payme
## 9. Qabul mezoni
Telefonda buyurtma berib, xodim tortib, yakuniy summa va farq to‘g‘ri chiqishi.

## 10. Qo‘shimcha: kuryer (dostavka)
- Buyurtma faqat sayt orqali beriladi. Joylashuv xaritada belgilanadi (Leaflet + OpenStreetMap), yetkazishda majburiy.
- Rol: kuryer, filialga biriktiriladi. Order.courier maydoni qo‘shiladi.
- Filial xodimi tortadi va kuryer tayinlaydi (courier_assign).
- /courier/: o‘ziga tayinlangan buyurtmalar, xaritada ochish, “Yo‘lga chiqdim” (on_way), “Yetkazdim” (done) — courier_status (POST).
- Kuryer faqat o‘z buyurtmasini ko‘radi va o‘zgartiradi.
