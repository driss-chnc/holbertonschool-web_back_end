#!/usr/bin/env python3
"""Update the topics of school documents."""


def update_topics(mongo_collection, name, topics):
    """Update topics for all schools matching the name."""
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )