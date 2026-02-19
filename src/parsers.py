def parse_sparse_table(table):
    result = []
    for entry in table:
        range_str, modifier = entry
        if "-" in range_str:
            start, end = map(int, range_str.split("-"))
            for val in range(start, end + 1):
                result.append([val, modifier])
        else:
            result.append([int(range_str), modifier])
    return result

def parse_additive_table(table):
    """Builds a table where increasing rows contain all values before them."""

    result = []
    currkey = table[0][0]
    acc = table[0][1]
    if type(acc) is str:
        acc = [acc]

    for key, val in table[1:]:
        if key > currkey + 1: 
            # fill in the in-between vals
            for i in range(currkey + 1, key):
                result.append((i, acc[:]))       
        if type(val) is str:
            val = [val]
        
        acc += val
                        
        result.append((key, acc[:]))

    return result