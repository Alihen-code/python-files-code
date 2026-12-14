def unique(items):
    seen = set()
    result = []
    for x in items:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result

print(unique([1,1,4,5,5,6,2,3]))
print(unique(['a','b','c','a','d','b']))
