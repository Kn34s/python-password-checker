# Python Şifre Kontrolü

Terminalde örnek bir şifrenin hangi biçim kurallarını karşıladığını gösteren eğitim projesi. Python 3.9+ ile çalışır. Ek paket gerekmez.

## Kullanım

Proje klasöründe programı başlatın.

    python index.py

Girdi ekranda görünür. Yalnızca uydurma örnekler kullanın.

## Puanlama

En az 12 karakter, büyük harf, küçük harf, 0–9 arası rakam ve ASCII noktalama işareti için birer puan verilir. Aynı karakterin art arda en az üç kez geçtiği her grup bir puan düşürür. Puan sıfırın altına inmez.

Örneğin `aaaBBB123!!!` beş koşulu da karşılar. Üç tekrar grubu nedeniyle sonuç 2/5 olur.

Puan, parolanın tahmin edilebilirliğini veya daha önce bir veri sızıntısında yer alıp almadığını ölçmez.

## Testler

    python -m unittest -v
