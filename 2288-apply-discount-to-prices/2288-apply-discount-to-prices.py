class Solution:
    def discountPrices(self, sentence, discount):
        result = []

        for word in sentence.split():
            if word.startswith('$') and word[1:].isdigit():
                price = int(word[1:])
                new_price = price * (100 - discount) / 100
                result.append(f"${new_price:.2f}")
            else:
                result.append(word)

        return " ".join(result)