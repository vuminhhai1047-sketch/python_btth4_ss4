

number = 53
count = 5
i = 0

guess_number = 0

while guess_number != number and count != 0:
    guess_number = int(input(f'Lượt đoán {i + 1} - Nhập số của bạn:'))


    if guess_number != number and guess_number < number:
        print('=> Gợi ý: Số của bạn nhỏ hơn mã may mắn!')
    elif guess_number != number and guess_number > number:
        print('=> Gợi ý: Số của bạn lớn hơn mã may mắn!')
    else:
        print('=> Chúc mừng ! Bạn đã đoán chính xác mã số may mắn')
        print('--- TRÒ CHƠI KẾT THÚC ---')

    print(f'Bạn còn {count - 1} lần đoán')

    count -= 1
    i += 1

if guess_number != number:
    print('Bạn đã hết lượt đoán!')

