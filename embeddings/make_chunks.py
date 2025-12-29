"""
Chunk Maker
Membagi text panjang menjadi chunks yang lebih kecil untuk embedding
"""
from typing import List, Dict


def make_chunks(text: str, max_length: int = 500, overlap: int = 50) -> List[str]:
    """
    Membagi text menjadi chunks dengan overlap
    
    Args:
        text: Text yang akan di-chunk
        max_length: Panjang maksimal setiap chunk (dalam karakter)
        overlap: Jumlah karakter overlap antar chunk
    
    Returns:
        List of text chunks
    """
    if len(text) <= max_length:
        return [text]
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + max_length
        
        # Cari akhir kalimat terdekat
        if end < len(text):
            # Cari titik, tanda tanya, atau tanda seru terdekat
            for delimiter in ['. ', '? ', '! ', '\n']:
                last_delimiter = text[start:end].rfind(delimiter)
                if last_delimiter != -1:
                    end = start + last_delimiter + len(delimiter)
                    break
        
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        
        # Move start position with overlap
        start = end - overlap if end < len(text) else end
    
    return chunks


def chunk_football_data(data_chunks: List[Dict]) -> List[Dict]:
    """
    Process football data chunks, splitting if necessary
    
    Args:
        data_chunks: List of normalized data chunks
    
    Returns:
        List of processed chunks ready for embedding
    """
    processed_chunks = []
    
    for chunk in data_chunks:
        text = chunk.get("text", "")
        
        # Jika text terlalu panjang, split menjadi sub-chunks
        if len(text) > 500:
            sub_chunks = make_chunks(text, max_length=500, overlap=50)
            
            for i, sub_chunk in enumerate(sub_chunks):
                new_chunk = chunk.copy()
                new_chunk["text"] = sub_chunk
                new_chunk["chunk_index"] = i
                new_chunk["total_chunks"] = len(sub_chunks)
                processed_chunks.append(new_chunk)
        else:
            chunk["chunk_index"] = 0
            chunk["total_chunks"] = 1
            processed_chunks.append(chunk)
    
    return processed_chunks


def test_chunking():
    """Test chunking functionality"""
    long_text = """
    Manchester United adalah klub sepak bola profesional yang berbasis di Old Trafford, 
    Manchester, Inggris. Klub ini berkompetisi di Liga Premier Inggris. Didirikan pada tahun 1878 
    dengan nama Newton Heath LYR Football Club, klub ini berganti nama menjadi Manchester United 
    pada tahun 1902. Manchester United telah memenangkan 20 gelar Liga Inggris, 12 Piala FA, 
    5 Piala Liga, dan 21 Community Shield. Di tingkat internasional, mereka telah memenangkan 
    3 Piala Champions UEFA, 1 Piala Winners UEFA, 1 Piala Super UEFA, 1 Piala Intercontinental, 
    dan 1 Piala Dunia Antarklub FIFA.
    """
    
    chunks = make_chunks(long_text, max_length=200, overlap=30)
    
    print(f"✅ Created {len(chunks)} chunks")
    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i+1}:")
        print(f"Length: {len(chunk)}")
        print(f"Text: {chunk[:100]}...")


if __name__ == "__main__":
    test_chunking()
