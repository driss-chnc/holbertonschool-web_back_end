#!/usr/bin/env python3
"""Update the topics of a school document."""


def update_topics(mongo_collection, name, topics):
    """Update the topics of a school based on its name."""
    mongo_collection.update_one(
        {"name": name},
        {"$set": {"topics": topics}}
    )