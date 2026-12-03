#!/usr/bin/env python3
"""Deletion-resilient hypermedia pagination."""

import csv
from typing import List, Dict


class Server:
    """Server class to paginate a database of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self):
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Return the cached dataset."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset indexed by its original sorting position."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(
        self, index: int = None, page_size: int = 10
    ) -> Dict:
        """Return a deletion-resilient paginated dataset with metadata."""
        if index is None:
            index = 0

        assert isinstance(index, int) and 0 <= index < len(self.dataset())
        assert isinstance(page_size, int) and page_size > 0

        indexed_dataset = self.indexed_dataset()

        selected_keys = [
            key for key in sorted(indexed_dataset.keys())
            if key >= index
        ][:page_size]

        data = [indexed_dataset[key] for key in selected_keys]

        next_index = selected_keys[-1] + 1 if selected_keys else None

        return {
            "index": index,
            "next_index": next_index,
            "page_size": len(data),
            "data": data
        }
