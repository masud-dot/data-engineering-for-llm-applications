echo '<p>Referral now needed above GBP 50000.</p>' \
  >> data/landing/guidelines/east/GL-0002.html
make run-local RUN_ID=d1
make trace CHUNK=0354d6633805dfdc:4f10816a429b3043:0000
