import math

def giai_pt_bac_2(a, b, c):
    if a == 0:
        if b == 0:
            return "Phuong trinh vo so nghiem." if c == 0 else "Phuong trinh vo nghiem."
        x = -c / b
        return f"Phuong trinh bac nhat co nghiem: x = {x}"

    delta = b * b - 4 * a * c
    if delta < 0:
        return "Phuong trinh vo nghiem (delta < 0)."
    elif delta == 0:
        x = -b / (2 * a)
        return f"Phuong trinh co nghiem kep: x1 = x2 = {x}"
    else:
        sqrt_delta = math.sqrt(delta)
        x1 = (-b - sqrt_delta) / (2 * a)
        x2 = (-b + sqrt_delta) / (2 * a)
        return f"Phuong trinh co 2 nghiem phan biet: x1 = {x1}, x2 = {x2}"

def main():
    try:
        a = float(input("Nhap a: "))
        b = float(input("Nhap b: "))
        c = float(input("Nhap c: "))
        print(giai_pt_bac_2(a, b, c))
    except ValueError:
        print("Vui long nhap dung so thuc!")

if __name__ == "__main__":
    main()
