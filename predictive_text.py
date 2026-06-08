common_words = [
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "i", "it", "for", "not", "on", "with",
    "he", "as", "you", "do", "at", "this", "but", "his", "by", "from", "they", "we", "say", "her",
    "she", "or", "an", "will", "my", "one", "all", "would", "there", "their", "what", "so", "up", "out",
    "if", "about", "who", "get", "which", "go", "me", "when", "make", "can", "like", "time", "no", "just",
    "him", "know", "take", "people", "into", "year", "your", "good", "some", "could", "them", "see",
    "other", "than", "then", "now", "look", "only", "come", "its", "over", "think", "also", "back",
    "after", "use", "two", "how", "our", "work", "first", "well", "way", "even", "new", "want", "because",
    "any", "these", "give", "day", "most", "us", "hello", "world", "virtual", "keyboard", "augmented",
    "reality", "computer", "vision", "predictive", "text", "voice", "hybrid", "input", "futuristic"
]

class PredictiveText:
    def __init__(self):
        self.words = sorted(common_words)

    def get_suggestions(self, prefix, max_count=3):
        prefix = prefix.lower()
        if not prefix:
            return []
        
        suggestions = []
        for word in self.words:
            if word.startswith(prefix):
                suggestions.append(word)
                if len(suggestions) >= max_count:
                    break
                    
        return suggestions

if __name__ == "__main__":
    pt = PredictiveText()
    print("Suggestions for 'th':", pt.get_suggestions("th"))
    print("Suggestions for 'vo':", pt.get_suggestions("vo"))
    print("Suggestions for 'key':", pt.get_suggestions("key"))
