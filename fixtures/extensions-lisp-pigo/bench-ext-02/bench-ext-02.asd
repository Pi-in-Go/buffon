;;;; SPDX-License-Identifier: MIT
;;;; bench-ext-02: a pig subprocess extension; the pig-sdk system is the staged SDK.
(asdf:defsystem "bench-ext-02"
  :depends-on ("pig-sdk")
  :serial t
  :components ((:file "bench-ext-02")))
