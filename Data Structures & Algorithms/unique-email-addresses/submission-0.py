class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        result = []
        for item in emails:
            separate_by = item.split("@")
            local_name = separate_by[0]
            domain_name = separate_by[1]

            plus_sign_removed = local_name.split("+")

            data = plus_sign_removed[0].replace(".", "")
            result.append(data + domain_name)
        
        return len(set(result))