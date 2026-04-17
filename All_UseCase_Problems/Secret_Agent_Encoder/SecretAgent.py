class SecretAgent:

    def encrypt(self):

        try:
            input_str = input(" enter any sentence in string ")

            if not input_str.strip():
                print({})
                return
            if input_str.strip().isdigit():
                raise ValueError(" Invalid input Only Digits Not allowed ")

            words_list = input_str.split()
            print(words_list)
            encrypted_dic = {}

            for word in words_list:
                if not word.strip():
                    continue
                else:
                    encrypted_word = "".join(map(lambda c: chr(ord(c) + 2), word))
                    encrypted_dic[word] = encrypted_word

            print(encrypted_dic)


        except ValueError as e:
            print(e)
        except Exception as e:
            print(e)


s = SecretAgent()
s.encrypt()
