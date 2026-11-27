import os

# Time Complexity: O(N + Q)
# Space Complexity: O(N)
def matchingStrings(stringList, queries):
    counts = {}

    for word in stringList:
        counts[word] = counts.get(word, 0) + 1

    results = []
    for q in queries:
        results.append(counts.get(q, 0))

    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    stringList_count = int(input().strip())
    stringList = []
    for _ in range(stringList_count):
        stringList_item = input()
        stringList.append(stringList_item)
    queries_count = int(input().strip())
    queries = []
    for _ in range(queries_count):
        queries_item = input()
        queries.append(queries_item)
    res = matchingStrings(stringList, queries)
    fptr.write('\n'.join(map(str, res)))
    fptr.write('\n')
    fptr.close()
