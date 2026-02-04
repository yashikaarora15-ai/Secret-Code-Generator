# Secret Code Generator 

A Python program that encodes and decodes messages using a simple
secret logic. It supports full sentences and paragraphs while
preserving spaces between words.

## How It Works
- If a word has **3 or fewer characters**, it is reversed.
- If a word has **more than 3 characters**:
  - The first character is moved to the end
  - A random 3-letter prefix and suffix are added
- Decoding reverses the process to retrieve the original message.

