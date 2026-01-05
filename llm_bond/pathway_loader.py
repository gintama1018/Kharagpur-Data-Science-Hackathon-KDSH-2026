"""
Pathway Document Loader
=======================
Pathway is used strictly for document ingestion & chunk retrieval, not reasoning.
"""

from pathlib import Path
from typing import List, Optional
import json


class DocumentLoader:
    """
    Simple document loader for novels.
    
    For hackathon: Uses direct file reading.
    Pathway integration for chunking if needed for very large novels.
    """
    
    def __init__(self, novels_dir: str = "data/novels"):
        self.novels_dir = Path(novels_dir)
        self._cache = {}
    
    def load_novel(self, novel_id: str) -> str:
        """Load a novel by ID."""
        if novel_id in self._cache:
            return self._cache[novel_id]
        
        # Try different extensions
        for ext in [".txt", ".md", ".json"]:
            path = self.novels_dir / f"{novel_id}{ext}"
            if path.exists():
                content = path.read_text(encoding="utf-8")
                
                # Handle JSON format
                if ext == ".json":
                    try:
                        data = json.loads(content)
                        content = data.get("text", data.get("content", content))
                    except json.JSONDecodeError:
                        pass
                
                self._cache[novel_id] = content
                return content
        
        raise FileNotFoundError(f"Novel not found: {novel_id}")
    
    def load_backstory(self, backstory_path: str) -> dict:
        """Load a backstory file."""
        path = Path(backstory_path)
        content = path.read_text(encoding="utf-8")
        
        # Handle JSON format
        try:
            data = json.loads(content)
            return data
        except json.JSONDecodeError:
            return {"text": content, "story_id": path.stem}
    
    def list_novels(self) -> List[str]:
        """List all available novels."""
        novels = []
        for ext in [".txt", ".md", ".json"]:
            novels.extend([p.stem for p in self.novels_dir.glob(f"*{ext}")])
        return list(set(novels))
    
    def chunk_text(self, text: str, chunk_size: int = 4000, overlap: int = 500) -> List[str]:
        """
        Split text into overlapping chunks.
        
        Useful for processing very large novels in parts.
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            
            # Try to end at sentence boundary
            if end < len(text):
                last_period = chunk.rfind('.')
                if last_period > chunk_size * 0.5:
                    end = start + last_period + 1
                    chunk = text[start:end]
            
            chunks.append(chunk)
            start = end - overlap
        
        return chunks


# ============================================================
# PATHWAY INTEGRATION (for full implementation)
# ============================================================

def create_pathway_pipeline():
    """
    Create Pathway pipeline for document processing.
    
    NOTE: This is a placeholder. Full Pathway integration would include:
    - Real-time document watching
    - Vector indexing for semantic search
    - Streaming updates
    
    For hackathon MVP, direct file loading is sufficient.
    """
    try:
        import pathway as pw
        
        # Pathway table schema for documents
        # This would be used for more complex pipelines
        
        return None  # Return actual pipeline when needed
    except ImportError:
        print("Warning: Pathway not installed. Using direct file loading.")
        return None


# Global loader instance
_loader: Optional[DocumentLoader] = None


def get_loader() -> DocumentLoader:
    """Get or create document loader."""
    global _loader
    if _loader is None:
        _loader = DocumentLoader()
    return _loader
