import cv2

video_yolu = "test.mp4"
cap = cv2.VideoCapture(video_yolu)

if not cap.isOpened():
    print("Hata: Video dosyasi açilmadi!")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)
kare_sayisi = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("Kare okuma tamamlandi (video sonuna gelindi veya kare okunamadi).")
        break

    kare_sayisi += 1

    if kare_sayisi == 30:
        cv2.imwrite("ornek_kare.jpg", frame)

    kucuk_kare = cv2.resize(frame, (360, 640))
    cv2.imshow("Ilk Hafta - Video Okuma", kucuk_kare)

    if cv2.waitKey(16) & 0xFF == ord("q"):
        print("Kullanici 'q' tuşu ile videoyu erken kapatti.")
        break

print(f"Video FPS değeri: {fps:.2f}")
print(f"Toplam okunan kare sayisi: {kare_sayisi}")

cap.release()
cv2.destroyAllWindows()