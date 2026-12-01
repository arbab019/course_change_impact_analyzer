from difflib import SequenceMatcher
import re


def _normalize_topic(topic: str) -> str:
    """Topic text ko clean aur lowercase banata hai."""
    cleaned = re.sub(r"\s+", " ", topic.strip().lower())
    return cleaned


def _split_topics(topics_text: str) -> list[str]:
    """Comma-separated topics string ko clean list mein badalta hai."""
    if not topics_text:
        return []
    return [part.strip() for part in topics_text.split(",") if part.strip()]


def compare_topics(old_topics: str, new_topics: str) -> dict[str, list[str]]:
    """
    Old aur new topics string ko compare karke
    'added', 'removed', aur 'modified' topics nikaalta hai.
    """
    old_items = _split_topics(old_topics)
    new_items = _split_topics(new_topics)

    old_norm = [_normalize_topic(item) for item in old_items]
    new_norm = [_normalize_topic(item) for item in new_items]

    matched_old_idx: set[int] = set()
    matched_new_idx: set[int] = set()

    added: list[str] = []
    removed: list[str] = []
    modified: list[str] = []

    # 1. Pehle exact normalized matches nikaalein
    for i, o_norm in enumerate(old_norm):
        for j, n_norm in enumerate(new_norm):
            if j not in matched_new_idx and o_norm == n_norm:
                matched_old_idx.add(i)
                matched_new_idx.add(j)
                break

    # 2. Baaki topics mein similarity check karke 'modified' pehchanein
    for i, o_norm in enumerate(old_norm):
        if i in matched_old_idx:
            continue

        best_j = -1
        best_score = 0.0

        for j, n_norm in enumerate(new_norm):
            if j in matched_new_idx:
                continue
            score = SequenceMatcher(None, o_norm, n_norm).ratio()
            if score > best_score:
                best_score = score
                best_j = j

        # 0.55 threshold: kaafi milta-julta ho toh modified, warna alag
        if best_j != -1 and best_score >= 0.55:
            matched_old_idx.add(i)
            matched_new_idx.add(best_j)
            modified.append(f"{old_items[i]} -> {new_items[best_j]}")

    # 3. Jo bache, wo removed ya added hain
    for i, o_item in enumerate(old_items):
        if i not in matched_old_idx:
            removed.append(o_item)

    for j, n_item in enumerate(new_items):
        if j not in matched_new_idx:
            added.append(n_item)

    return {
        "added": added,
        "removed": removed,
        "modified": modified,
    }
