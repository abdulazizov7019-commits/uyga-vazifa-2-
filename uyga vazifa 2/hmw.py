# ===========================
# File13
# ===========================

def file13():
    with open("input.txt") as f:
        nums = list(map(int, f.read().split()))

    musbat = [x for x in nums if x > 0][::-1]
    manfiy = [x for x in nums if x < 0][::-1]

    with open("musbat.txt", "w") as f:
        for x in musbat:
            f.write(str(x) + " ")

    with open("manfiy.txt", "w") as f:
        for x in manfiy:
            f.write(str(x) + " ")


# ===========================
# File14
# ===========================

def file14():
    with open("input.txt") as f:
        nums = list(map(float, f.read().split()))

    orta = sum(nums) / len(nums)

    with open("output.txt", "w") as f:
        f.write(str(orta))


# ===========================
# File15
# ===========================

def file15():
    with open("input.txt") as f:
        nums = list(map(float, f.read().split()))

    yigindi = sum(nums[1::2])

    with open("output.txt", "w") as f:
        f.write(str(yigindi))


# ===========================
# File16
# ===========================

def file16():
    with open("input.txt") as f:
        nums = list(map(int, f.read().split()))

    if not nums:
        result = 0
    else:
        result = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                result += 1

    with open("output.txt", "w") as f:
        f.write(str(result))


# ===========================
# File17
# ===========================

def file17():
    with open("input.txt") as f:
        nums = list(map(int, f.read().split()))

    natija = []
    count = 1

    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            count += 1
        else:
            natija.append(count)
            count = 1

    natija.append(count)

    with open("output.txt", "w") as f:
        for x in natija:
            f.write(str(x) + " ")


# ===========================
# File18
# ===========================

def file18():
    with open("input.txt") as f:
        nums = list(map(float, f.read().split()))

    idx = -1

    for i in range(1, len(nums) - 1):
        if nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
            idx = i
            break

    with open("output.txt", "w") as f:
        f.write(str(idx))


# ===========================
# File19
# ===========================

def file19():
    with open("input.txt") as f:
        nums = list(map(float, f.read().split()))

    idx = -1

    for i in range(1, len(nums) - 1):
        if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
            idx = i
            break

    with open("output.txt", "w") as f:
        f.write(str(idx))


# ===========================
# File20
# ===========================

def file20():
    with open("input.txt") as f:
        nums = list(map(float, f.read().split()))

    count = 0

    for i in range(1, len(nums) - 1):
        if (nums[i] < nums[i - 1] and nums[i] < nums[i + 1]) or \
           (nums[i] > nums[i - 1] and nums[i] > nums[i + 1]):
            count += 1

    with open("output.txt", "w") as f:
        f.write(str(count))


# ===========================
# File21
# ===========================

def file21():
    with open("input.txt") as f:
        nums = list(map(float, f.read().split()))

    indekslar = []

    for i in range(1, len(nums) - 1):
        if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
            indekslar.append(i)

    with open("output21.txt", "w") as f:
        for x in indekslar:
            f.write(str(x) + " ")


# ===========================
# File22 —
# ===========================

def file22():
    with open("input.txt") as f:
        nums = list(map(float, f.read().split()))

    indekslar = []

    for i in range(1, len(nums) - 1):
        if (nums[i] < nums[i - 1] and nums[i] < nums[i + 1]) or \
           (nums[i] > nums[i - 1] and nums[i] > nums[i + 1]):
            indekslar.append(i)

    indekslar.sort(reverse=True)

    with open("output22.txt", "w") as f:
        for x in indekslar:
            f.write(str(x) + " ")
