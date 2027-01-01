;;;; SPDX-License-Identifier: MIT
;;;; bench-ext-07: a pig subprocess extension; the pig-sdk system is the staged SDK.
(asdf:defsystem "bench-ext-07"
  :depends-on ("pig-sdk")
  :serial t
  :components ((:file "bench-ext-07")))
