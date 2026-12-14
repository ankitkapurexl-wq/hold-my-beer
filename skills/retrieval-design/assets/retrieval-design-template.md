# Retrieval design: <use case>

## Corpus
| Source | Type | Volume | Languages | Update frequency | Owner | Access rule |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

## Chunking
| Document type | Approach | Size / overlap | Kept intact | Parent returned? |
|---|---|---|---|---|
|  |  |  |  |  |

## Metadata on every chunk
source · title · section path · date · version · language · type · access attributes: <list>

## Search
- Method: keyword / dense / hybrid (fusion: <method>)
- Embedding model: <name, version, dimension>
- k retrieved: <n>; reranker: <none / name>, top <n> kept
- Query processing: <rewriting, filters>
- Not-found rule: <threshold or check>

## Permissions
Filtered at query time on: <attributes>, using the end user's identity from <identity provider>

## Freshness
New or changed documents searchable within <time>; deletions removed within <time>; mechanism: <schedule / event>

## Retrieval eval
| Slice | Questions | Hit rate @k | MRR | No-answer accuracy | Target |
|---|---|---|---|---|---|
| all |  |  |  |  |  |
