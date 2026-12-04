#!/usr/bin/env python3
"""Find schools based on a specific topic."""


def schools_by_topic(mongo_collection, topic):
    """Return schools that cover the given topic."""
    return list(mongo_collection.find({"topics": topic}))