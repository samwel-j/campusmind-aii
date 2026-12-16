# Week 5 Notes

## 1. Why predicate form?
A predicate fact such as ("offers", "Library", "Study") keeps the relationship and the things separate.
This lets a program search inside facts and fill in a blank, for example "which places are academic spaces?",
using one general function. In propositional form, each statement is a single True/False variable such as
LibraryOffersStudy. The program cannot see that the Library or Study are inside that name, so it cannot
answer "who offers Study?" without me checking each variable by hand.

## 2. Semantic network

![Semantic network](network.jpg)

The picture shows that the Library and Science Lab are connected through the shared node AcademicSpace,
which is hard to notice when reading the list line by line.
