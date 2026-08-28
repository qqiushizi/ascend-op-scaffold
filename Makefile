.PHONY: check build deploy test bench docs

check:
	bash scripts/check_env.sh

build:
	bash scripts/build.sh

deploy:
	bash scripts/deploy_opp.sh

test:
	bash scripts/test.sh

bench:
	bash scripts/bench.sh

docs:
	@echo "docs/ 下按 00-10 顺序阅读；新增设计/优化记录请放入对应子目录"

