;;;; SPDX-License-Identifier: MIT
;;;; bench-ext-10: a pig subprocess extension; the pig-sdk system is the staged SDK.
(asdf:defsystem "bench-ext-10"
  :depends-on ("pig-sdk")
  :serial t
  :components ((:file "bench-ext-10")))
