class Solution:
    def removeSubfolders(self, folder: List[str]) -> List[str]:

        trie = {}

        for path in folder:
            node = trie
            parts = path.split("/")[1:]

            for part in parts:
                if part not in node:
                    node[part] = {}
                node = node[part]

            node["#"] = True
        

        res = []

        def dfs(node, path):
            if "#" in node:
                res.append(path)
                return
            for name in node:
                dfs(node[name], path + "/" + name)

        dfs(trie, "")
        return res 
        