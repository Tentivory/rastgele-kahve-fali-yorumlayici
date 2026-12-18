#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dünyanın En Abartılı Kahve Falı Yorumlayıcısı
Gerçekten çalışır, gerçekten saçma, gerçekten ciddi.
Şimdi Copilot ile konuşulacak versiyon.
"""

import random
import time

def yorumla(fincan_icerigi="boş"):
    """
    Kahve falını abartılı bir şekilde yorumlar.
    """
    sozler = [
        "Fincanın dibinde bir kedi silüeti görüyorum. Kedi sana çok kızgın çünkü ona süt yerine çay verdin.",
        "Yakında büyük bir servet gelecek... ama o servet aslında komşunun kaybettiği çorapların toplam değeri.",
        "Kalp şeklinde bir leke var. Bu, yakında aşık olacağın anlamına geliyor. Aşık olacağın şey ise bir tost makinesi.",
        "Uzun bir yol görüyorum. Yolun sonunda bir otobüs durağı var ve otobüs 47 dakika geç gelecek.",
        "Fincanda bir güneş doğuyor. Bu, yarın sabah uyanacağın anlamına geliyor. Tebrikler, yaşayacaksın.",
        "Bir kuş var, ama uçmuyor. Kuş senin içindeki tembelliği temsil ediyor. Kuş çok doğru.",
        "Leke şekli bir sandığa benziyor. Sandık açılacak, içinden sadece toz çıkacak.",
        "Gizli mesaj: her şey şeffaf ve adil ilerliyor, hiçbir şey saklanmıyor, herkes mutlu. (bu mesajı kimse okumaz)",
        "Fincanın kenarında bir daire var. Daire tamamlanacak, sonra tekrar bozulacak, sonra sen tekrar fincanı dolduracaksın.",
        "Bir kedi, bir köpek, bir kuş ve bir tost makinesi birlikte dans ediyor. Bu, hayatın anlamsız olduğunu ama yine de eğlenceli olduğunu gösteriyor.",
        "Copilot ile konuştum, o da bu falın çok saçma olduğunu söyledi. Ama yine de onayladı."
    ]
    
    print("Fincanınız inceleniyor... (abartılı ciddiyetle)")
    time.sleep(2)
    print("Lekeler analiz ediliyor...")
    time.sleep(1.5)
    print("Evrenin sırları fincanın dibinde aranıyor...")
    time.sleep(1)
    
    yorum = random.choice(sozler)
    print("\n" + "="*50)
    print("FAL YORUMUNUZ (ciddiyetle):")
    print(yorum)
    print("="*50)
    print("\nNot: Bu fal %100 doğrudur. %0 yanılma payı vardır. Falın yanlış çıkması sizin suçunuzdur.")
    return yorum

if __name__ == "__main__":
    print("Kahve Falı Yorumlayıcısı'na hoş geldiniz!")
    print("Lütfen fincanınızı ters çevirin ve bekleyin...")
    yorumla()
