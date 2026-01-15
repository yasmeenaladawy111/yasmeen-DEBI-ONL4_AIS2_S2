class EmailProcessor:
    def __init__(self, email_address):
        self.email = email_address

    def get_domain_type(self):
        """
        Task-1: Uses elif to determine the domain type.
        """
        # Check for .com
        if self.email.endswith(".com"):
            return "Commercial Domain"
        # Check for .edu
        elif self.email.endswith(".edu"):
            return "Educational Domain"
        # Default case
        else:
            return "Other Domain"

    def parse(self):
        
        if self.email.count('@') != 1:
            return "Invalid email"
        
        parts = self.email.split('@')
        username = parts[0]
        domain_part = parts[1]

        if '.' not in domain_part:
            return "Invalid email"

       
        domain_name = domain_part.rsplit('.', 1)[0]
        
        
        d_type = self.get_domain_type()

        return f"Username: {username}, Domain: {domain_name}, Type: {d_type}"


class MessageDecoder:
    def __init__(self, raw_string, task_number):
        self.raw_string = raw_string
        self.task_number = task_number

    def _extract_core(self):
        """
        Extracts only letters/spaces without Regex.
        """
        cleaned = []
        for char in self.raw_string:
            if char.isalpha() or char.isspace():
                cleaned.append(char)
        
        
        full_str = "".join(cleaned).strip()
        words = full_str.split()
        
        if len(words) >= 2:
            return words[0], words[1]
        return "", ""

    def _substitute_char(self, char):
        """
        Uses elif to handle substitution rules based on the Task Number.
        """
        # Task 3 Rules: 
        if self.task_number == 3:
            if char == 'I':
                return 'E'
            elif char == 'O':
                return 'U'
        
        # Task 4 
        elif self.task_number == 4:
            if char == 'E':
                return 'A'
            elif char == 'U':
                return 'O'
        
        
        return char

    def decode(self):
        word1, word2 = self._extract_core()
        
        if not word1:
            return "Error: Could not extract message"

        # Reverse first word
        reversed_word1 = word1[::-1]

        
        processed_word2 = ""
        for char in word2:
            processed_word2 += self._substitute_char(char)

        return f"{reversed_word1} {processed_word2}"


# --- Main Execution ---

def run():
    output = []

    # Task 1
    processor = EmailProcessor("Amit_ml@gmail.edu")
    output.append("--- Task 1 ---")
    output.append(processor.parse())

    # Task 2 
    decoder2 = MessageDecoder("###!!@mocleW EPGTQ!!!6789", task_number=2)
    output.append("\n--- Task 2 ---")
    output.append(decoder2.decode())

    # Task 3 
    decoder3 = MessageDecoder("&&&**$gnirts PLIO!!@1234", task_number=3)
    output.append("\n--- Task 3 ---")
    output.append(decoder3.decode())

    # Task 4 
    decoder4 = MessageDecoder("##$$$@!yalpstcejorp EPUVT****9887", task_number=4)
    output.append("\n--- Task 4 ---")
    output.append(decoder4.decode())

    # Print and Save
    with open("task_solutions_elif.txt", "w") as f:
        for line in output:
            print(line)
            f.write(line + "\n")

if __name__ == "__main__":
    run()