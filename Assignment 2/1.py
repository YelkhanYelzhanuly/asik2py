nums = list(map(int, input().split()))

if len(set(nums)) < 2:
    print("No second largest element")
else:
    first = second = float('-inf')

    for num in nums:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num

    print(second)