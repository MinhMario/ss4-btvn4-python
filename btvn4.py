import random

lucky_number = random.randint(1, 100)
max_turns = 5

print(" Chào mừng đến với trò chơi đoán số!")
print("Hãy đoán một số từ 1 đến 100. Bạn có 5 lượt.\n")

for turn in range(1, max_turns + 1):
    guess = int(input(f"Lượt {turn}/5 - Nhập số của bạn: "))
    if guess == lucky_number:
        print(f" Chúc mừng! Bạn đã đoán đúng số {lucky_number}. Bạn trúng quà đặc biệt!")
        break
    elif guess > lucky_number:
        print(" Số bạn nhập LỚN HƠN mã số may mắn. Hãy thử lại!")
    else:
        print(" Số bạn nhập NHỎ HƠN mã số may mắn. Hãy thử lại!")

    if turn == max_turns:
        print(f"\n Bạn đã hết lượt! Mã số may mắn là {lucky_number}. Chúc may mắn lần sau!")