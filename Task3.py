def triangle_area(a, b, c):
    """აბრუნებს სამკუთხედის ტიპს და ფართობს, ან შეცდომის შეტყობინებას."""
    if any(x <= 0 for x in (a, b, c)):
        return "შეცდომა: გვერდი არ შეიძლება იყოს უარყოფითი ან 0."

    if a + b <= c or a + c <= b or b + c <= a:
        return "შეცდომა: ასეთი სამკუთხედი არ არსებობს."

    if a == b == c:
        kind = "ტოლგვერდა"
        area = 3 ** 0.5 / 4 * a ** 2
    else:
        kind = "ტოლფერდა" if a == b or b == c or a == c else "სხვადასხვაგვერდა"
        p = (a + b + c) / 2
        area = (p * (p - a) * (p - b) * (p - c)) ** 0.5

    return f"{kind} სამკუთხედი, ფართობი: {area:.2f}"


try:
    a, b, c = map(float, input("შეიყვანეთ 3 გვერდი: ").split())
except ValueError:
    print("შეცდომა: შეიყვანეთ ზუსტად სამი რიცხვი, გამოყოფილი ჰარით.")
else:
    print(triangle_area(a, b, c))