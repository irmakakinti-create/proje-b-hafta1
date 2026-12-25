import cv2

video = cv2.VideoCapture("test.mp4")

basarili, ilk_kare = video.read()
ilk_gri = cv2.cvtColor(ilk_kare, cv2.COLOR_BGR2GRAY)

while True:
    basarili, kare = video.read()

    if not basarili:
        break

    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)

    fark = cv2.absdiff(ilk_gri, gri)

    _, maske = cv2.threshold(fark, 30, 255, cv2.THRESH_BINARY)

    cv2.imshow("Orijinal", kare)
    cv2.imshow("Fark Maskesi", maske)

    tus = cv2.waitKey(30) & 0xFF
    if tus == ord("s"):
        cv2.imwrite("orijinal_kare.jpg", kare)
        cv2.imwrite("fark_maskesi.jpg", maske)
        print("Goruntuler kaydedildi.")

    if tus == ord("q"):
        break

video.release()
cv2.destroyAllWindows()