import password_checker as pc


def main():
    while True:
        password = input("Örnek şifre girin: ")
        if password.strip():
            break
        print("Şifre boş bırakılamaz!")

    checks, repeats, score = pc.analyze(password)
    for label, passed in checks.items():
        print("[+]" if passed else "[-]", label)

    if repeats:
        print(f"[-] Tekrar grubu sayısı: {repeats} (-{repeats} puan)")
    else:
        print("[+] Art arda üç veya daha fazla aynı karakter yok.")

    levels = ("Çok zayıf", "Çok zayıf", "Zayıf", "Orta", "İyi", "Çok iyi")
    print(f"Şifre puanı: {score}/5 ({levels[score]})")
    print("Bu puan yalnızca biçim kurallarını değerlendirir.")


if __name__ == "__main__":
    main()
