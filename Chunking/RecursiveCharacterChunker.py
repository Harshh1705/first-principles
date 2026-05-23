import re
class RecursiveCharacterChunker:
    def __init__(self, text:str, chunk_size:int, chunk_overlap:int):
        self.text = text
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def get_chunks(self):
        if len(self.text)<self.chunk_size:
            return [self.text]
        
        # chars = ["\n", "," ]
        chars = ["\n\n", "\n", " ", ";", ":", "\t"]
        return self._recur_split(self.text, chars, 0)        
        
    def _recur_split(self, text, char, i):
        chunks = []
        if len(text)<self.chunk_size:
            return [text]
        if i >= len(char):
            return [text]
        candidates = re.split(char[i], text)
        for ele in candidates:
            if len(ele)>self.chunk_size:
                res = self._recur_split(ele, char, i+1)
                for j in res:
                    chunks.append(j)
                    
            else:
                chunks.append(ele)
        return chunks
    
# text = "This is a sample sentence. It is used to test recursive chunking, which splits text based on hierarchy.\n\nThis is a new paragraph to verify newline splitting."

# print(RecursiveCharacterChunker(text, chunk_size=5, chunk_overlap=0).get_chunks())
        
        
        
        
                
        
        