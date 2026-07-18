\# SOON AI Enterprise Database Schema



Version: 1.0

Status: Draft



\---



\## Tables



1\. users

2\. documents

3\. knowledge\_files

4\. conversations

5\. reports

6\. activity\_logs



\---



\## Relationships



users

&#x20;├── documents

&#x20;├── conversations

&#x20;├── reports

&#x20;└── activity\_logs



documents

&#x20;└── knowledge\_files



reports

&#x20;└── documents



\---



\## Primary Keys



All tables use UUID.



\---



\## Timestamp Columns



created\_at

updated\_at



\---



\## Soft Delete



deleted\_at



Future Feature



\---



\## Audit



activity\_logs table stores all user actions.

