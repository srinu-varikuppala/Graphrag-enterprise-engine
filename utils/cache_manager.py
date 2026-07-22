import json
from pathlib import Path


class CacheManager:
    """
    Simple JSON-based cache manager.

    Stores question -> answer mappings to avoid
    repeated LLM API calls.
    """

    def __init__(self, cache_file):

        self.cache_file = Path(cache_file)

        # Create parent directory if needed
        self.cache_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Create cache file if it doesn't exist
        if not self.cache_file.exists():

            with open(
                self.cache_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump({}, file, indent=4)

        self.cache = self._load()

    def _load(self):
        """
        Load cache from disk.
        """

        try:

            with open(
                self.cache_file,
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)

        except Exception:

            return {}

    def _save(self):
        """
        Save cache to disk.
        """

        with open(
            self.cache_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.cache,
                file,
                indent=4,
                ensure_ascii=False
            )

    def get(self, key):
        """
        Retrieve a cached value.

        Args:
            key (str)

        Returns:
            Any | None
        """

        return self.cache.get(key)

    def set(self, key, value):
        """
        Store a value in cache.

        Args:
            key (str)
            value (Any)
        """

        self.cache[key] = value
        self._save()

    def clear(self):
        """
        Remove all cached entries.
        """

        self.cache = {}
        self._save()

    def size(self):
        """
        Number of cached items.
        """

        return len(self.cache)

    def print_summary(self):

        print("\n")
        print("=" * 60)
        print("CACHE SUMMARY")
        print("=" * 60)
        print(f"Cached Items : {self.size()}")