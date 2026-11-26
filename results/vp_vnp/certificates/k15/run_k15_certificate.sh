#!/bin/sh
set -eu
CXX=${CXX:-g++}
"$CXX" -O3 -std=c++17 -fopenmp k15_certificate.cpp -o k15_certificate
./k15_certificate > k15_certificate.out 2> k15_certificate.err
cat k15_certificate.err
cat k15_certificate.out
