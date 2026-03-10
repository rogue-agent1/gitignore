#!/usr/bin/env python3
"""gitignore - Generate .gitignore files for any language/framework.

One file. Zero deps. Ignores right.

Usage:
  gitignore.py python                → Python .gitignore
  gitignore.py python node rust      → combined
  gitignore.py list                  → show available templates
  gitignore.py python -o .gitignore  → write to file
  gitignore.py python --append       → append to existing
"""

import argparse
import sys

TEMPLATES = {
    "python": """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
*.manifest
*.spec
pip-log.txt
pip-delete-this-directory.txt
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py,cover
.hypothesis/
.pytest_cache/
cover/
*.log
.env
.venv
env/
venv/
ENV/
.mypy_cache/
.ruff_cache/
.pytype/
""",
    "node": """# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
lerna-debug.log*
.pnpm-debug.log*
dist/
build/
.npm
.eslintcache
.env
.env.local
.env.*.local
*.tsbuildinfo
.next/
out/
.nuxt/
.cache/
coverage/
*.lcov
.nyc_output/
""",
    "rust": """# Rust
/target/
Cargo.lock
**/*.rs.bk
*.pdb
""",
    "go": """# Go
*.exe
*.exe~
*.dll
*.so
*.dylib
*.test
*.out
go.work
vendor/
""",
    "java": """# Java
*.class
*.log
*.jar
*.war
*.nar
*.ear
*.zip
*.tar.gz
*.rar
hs_err_pid*
replay_pid*
.gradle/
build/
!gradle/wrapper/gradle-wrapper.jar
.idea/
*.iml
out/
target/
""",
    "c": """# C/C++
*.o
*.obj
*.so
*.dylib
*.dll
*.a
*.lib
*.exe
*.out
*.app
build/
cmake-build-*/
.cache/
compile_commands.json
""",
    "swift": """# Swift
.DS_Store
/.build
/Packages
xcuserdata/
DerivedData/
.swiftpm/
*.playground/
*.xcodeproj/
!*.xcodeproj/project.pbxproj
!*.xcodeproj/xcshareddata/
*.xcworkspace/
!*.xcworkspace/contents.xcworkspacedata
Package.resolved
""",
    "ruby": """# Ruby
*.gem
*.rbc
/.config
/coverage/
/InstalledFiles
/pkg/
/spec/reports/
/spec/examples.txt
/test/tmp/
/test/version_tmp/
/tmp/
.bundle/
vendor/bundle
lib/bundler/man/
.rvmrc
.ruby-version
.ruby-gemset
Gemfile.lock
""",
    "macos": """# macOS
.DS_Store
.AppleDouble
.LSOverride
Icon
._*
.DocumentRevisions-V100
.fseventsd
.Spotlight-V100
.TemporaryItems
.Trashes
.VolumeIcon.icns
.com.apple.timemachine.donotpresent
.AppleDB
.AppleDesktop
""",
    "linux": """# Linux
*~
.fuse_hidden*
.directory
.Trash-*
.nfs*
""",
    "windows": """# Windows
Thumbs.db
Thumbs.db:encryptable
ehthumbs.db
ehthumbs_vista.db
*.stackdump
[Dd]esktop.ini
$RECYCLE.BIN/
*.lnk
""",
    "ide": """# IDE
.idea/
.vscode/
*.swp
*.swo
*~
.project
.settings/
.classpath
*.sublime-project
*.sublime-workspace
.fleet/
""",
    "terraform": """# Terraform
.terraform/
*.tfstate
*.tfstate.*
crash.log
crash.*.log
*.tfvars
*.tfvars.json
override.tf
override.tf.json
*_override.tf
*_override.tf.json
.terraformrc
terraform.rc
""",
    "docker": """# Docker
.dockerignore
docker-compose*.yml
""",
    "env": """# Environment
.env
.env.local
.env.*.local
.env.development
.env.production
*.pem
*.key
""",
}


def cmd_list(args):
    print("Available templates:")
    for name in sorted(TEMPLATES):
        lines = len([l for l in TEMPLATES[name].strip().split('\n') if l and not l.startswith('#')])
        print(f"  {name:<14} ({lines} patterns)")


def cmd_generate(args):
    output = []
    for name in args.templates:
        if name not in TEMPLATES:
            print(f"Unknown template: {name}. Use 'list' to see available.", file=sys.stderr)
            return 1
        output.append(TEMPLATES[name].strip())

    result = "\n\n".join(output) + "\n"

    if args.output:
        mode = "a" if args.append else "w"
        with open(args.output, mode) as f:
            if args.append:
                f.write("\n")
            f.write(result)
        action = "Appended to" if args.append else "Written to"
        print(f"{action} {args.output} ({len(args.templates)} templates)", file=sys.stderr)
    else:
        print(result)

    return 0


def main():
    parser = argparse.ArgumentParser(description="Generate .gitignore files")
    parser.add_argument("templates", nargs="*", help="Template names")
    parser.add_argument("-o", "--output", help="Output file")
    parser.add_argument("--append", action="store_true", help="Append to existing file")
    parser.add_argument("--list", action="store_true", help="List templates")

    args = parser.parse_args()

    if args.list or (args.templates and args.templates[0] == "list"):
        cmd_list(args)
        return 0

    if not args.templates:
        parser.print_help()
        return 1

    return cmd_generate(args)


if __name__ == "__main__":
    sys.exit(main())
