def subsets(nums):
    output = []
    def possible_subsets(remaining, picked):
        if remaining:
            possible_subsets(remaining[1:], picked + [remaining[0]])
            possible_subsets(remaining[1:], picked)
        else:
            output.append(picked)
    possible_subsets(nums, [])
    return output


def main():
    n = int(input())
    nums = list(map(int, input().split())) if n else []
    result = subsets(nums)
    result = sorted((sorted(x) for x in result))
    print(result)


if __name__ == "__main__":
    main()

