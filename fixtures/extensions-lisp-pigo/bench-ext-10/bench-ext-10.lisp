;;;; SPDX-License-Identifier: MIT
;;;; One of ten identical, trivial extensions for the Buffon overhead bench: a tool, a command and four event handlers.
;;;; Lisp SDK port of bench-ext-10.ts: same registrations, handlers, tool and replies.
(defpackage "bench-ext-10" (:use "COMMON-LISP"))
(in-package "bench-ext-10")

(defparameter *events* 0)

(pig:define-extension "bench-ext-10"
  (:tool "bench_tool_10" "Return a fixed string. Used by the overhead bench only."
         (pig:obj "type" "object"
                  "properties" (pig:obj "value" (pig:obj "type" "string"))
                  "additionalProperties" :false)
         (lambda (ctx params)
           (declare (ignore ctx params))
           (pig:obj "content" "bench 10 ok"
                    "details" (pig:obj "events" *events*))))
  (:command "bench-10" "Bench command 10"
            (lambda (ctx args) (declare (ignore ctx args)) nil))
  (:on :session-start (lambda (ctx data) (declare (ignore ctx data)) (incf *events*)))
  (:on :before-agent-start (lambda (ctx data) (declare (ignore ctx data)) (incf *events*)))
  (:on :tool-call (lambda (ctx data) (declare (ignore ctx data)) (incf *events*)))
  (:on :turn-end (lambda (ctx data) (declare (ignore ctx data)) (incf *events*))))
