def removeSubfolders(folder):
    """
    :type folder: List[str]
    :rtype: List[str]
    """

    folder_set = set(folder)
    res = []

    for i in folder:
        res.append(i)

        for j in range(len(i)):
            if i[j] == '/' and i[:j] in folder_set:
                res.pop()
                break

    return res

folder = ["/a","/a/b","/c/d","/c/d/e","/c/f"] 
print(removeSubfolders(folder))       