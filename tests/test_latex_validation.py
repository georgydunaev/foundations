"""Exercise the validator without requiring TeX or touching source outputs."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).with_name('test_latex_syntax.sh').resolve()


class LatexValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='latex fixtures ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        for command in ('dirname', 'basename', 'mktemp', 'mkdir', 'rm'):
            (self.bin / command).symlink_to(shutil.which(command))
        self.tree = self.root / 'project with spaces'
        (self.tree / 'tests').mkdir(parents=True)
        self.script = self.tree / 'tests' / SCRIPT.name
        shutil.copyfile(SCRIPT, self.script)
        self.master = self.tree / '001_foundations.tex'
        self.master.write_text(r'\documentclass{article}\begin{document}OK\end{document}')
        (self.tree / 'fragment.tex').write_text('not a master')
        self.log = self.root / 'calls'
        self.env = dict(os.environ, PATH=str(self.bin), CALL_LOG=str(self.log))

    def compiler(self, status=0):
        stub = self.bin / 'pdflatex'
        stub.write_text('''#!/bin/bash
printf '%s\\n' "$PWD" "$@" >> "$CALL_LOG"
for arg in "$@"; do
    case "$arg" in -output-directory=*) output=${arg#*=};; esac
done
printf 'scratch output' > "$output/result.pdf"
exit ''' + str(status) + '\n')
        stub.chmod(0o755)
        # Any automatic fallback is an error.
        fallback = self.bin / 'latexmk'
        fallback.write_text('#!/bin/bash\nexit 99\n')
        fallback.chmod(0o755)

    def run_script(self, *args):
        return subprocess.run(['/bin/bash', str(self.script), *map(str, args)],
                              cwd=self.root, env=self.env, text=True, capture_output=True)

    def test_default_master_and_cleanup(self):
        self.compiler()
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        calls = self.log.read_text().splitlines()
        self.assertIn('-halt-on-error', calls)
        self.assertIn('./001_foundations.tex', calls)
        self.assertNotIn('./fragment.tex', calls)
        output = next(x.split('=', 1)[1] for x in calls if x.startswith('-output-directory='))
        self.assertFalse(Path(output).parent.exists())
        self.assertFalse(list(self.tree.rglob('*.pdf')))

    def test_explicit_masters_with_spaces(self):
        self.compiler()
        other = self.tree / 'another master.tex'
        other.write_text(self.master.read_text())
        result = self.run_script(self.master.relative_to(self.root), other)
        self.assertEqual(result.returncode, 0, result.stderr)
        calls = self.log.read_text()
        self.assertIn('./another master.tex', calls)
        self.assertEqual(calls.count('-halt-on-error'), 2)
        outputs = [x for x in calls.splitlines() if x.startswith('-output-directory=')]
        self.assertNotEqual(outputs[0], outputs[1])

    def test_compiler_failure_propagates_and_stops(self):
        self.compiler(42)
        result = self.run_script(self.master, self.master)
        self.assertEqual(result.returncode, 42)
        self.assertNotIn('passed', result.stdout)
        calls = self.log.read_text().splitlines()
        self.assertEqual(calls.count('-halt-on-error'), 1)
        output = next(x.split('=', 1)[1] for x in calls if x.startswith('-output-directory='))
        self.assertFalse(Path(output).parent.exists())

    def test_missing_compiler(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 127)
        self.assertIn('pdflatex is not on PATH', result.stderr)

    def test_missing_master(self):
        self.compiler()
        result = self.run_script(self.root / 'missing.tex')
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.log.exists())


if __name__ == '__main__':
    unittest.main()
