import os,sys,unittest,subprocess
from unittest.mock import patch
from pathlib import Path
import importlib.util
spec=importlib.util.spec_from_file_location('planner_cli_tests',Path(__file__).resolve().parents[1]/'runtime/planner.py')
planner=importlib.util.module_from_spec(spec)
spec.loader.exec_module(planner)
class CliStartupTests(unittest.TestCase):
 def test_live_socket_preserved(self):
  with patch.dict(os.environ,{'WSL_DISTRO_NAME':'Ubuntu','WSL_INTEROP':'/run/WSL/live_interop'},clear=True),patch.object(Path,'is_socket',return_value=True):
   self.assertEqual(planner.windows_cli_env()['WSL_INTEROP'],'/run/WSL/live_interop')
 def test_stale_socket_repaired_without_changing_parent(self):
  with patch.dict(os.environ,{'WSL_DISTRO_NAME':'Ubuntu','WSL_INTEROP':'/run/WSL/dead_interop'},clear=True),patch.object(Path,'is_socket',lambda p:str(p)=='/run/WSL/2_interop'):
   self.assertEqual(planner.windows_cli_env()['WSL_INTEROP'],'/run/WSL/2_interop')
   self.assertEqual(os.environ['WSL_INTEROP'],'/run/WSL/dead_interop')
 def test_no_socket_does_not_invent_one(self):
  with patch.dict(os.environ,{'WSL_DISTRO_NAME':'Ubuntu'},clear=True),patch.object(Path,'is_socket',return_value=False):
   self.assertNotIn('WSL_INTEROP',planner.windows_cli_env())
 def test_native_environment_preserved(self):
  with patch.dict(os.environ,{'PATH':'abc'},clear=True):self.assertEqual(planner.windows_cli_env(),{'PATH':'abc'})
 def test_path_cli_does_not_require_powershell(self):
  with patch.dict(os.environ,{},clear=True),patch.object(planner.shutil,'which',side_effect=lambda x:'/bin/lms' if x=='lms' else None),patch.object(planner.subprocess,'run') as run:
   self.assertEqual(planner.cli_path(),'/bin/lms');run.assert_not_called()
 def test_bad_config_remains_an_error(self):
  with patch.dict(os.environ,{'YUE2_LMS_CLI':'/missing.exe'},clear=True):
   with self.assertRaisesRegex(RuntimeError,'YUE2_LMS_CLI'):planner.cli_path()
 def test_powershell_error_is_actionable(self):
  error=subprocess.CalledProcessError(1,'powershell',stderr=b'connection failed')
  with patch.dict(os.environ,{},clear=True),patch.object(planner.shutil,'which',side_effect=lambda x:'/bin/powershell.exe' if x=='powershell.exe' else None),patch.object(planner.subprocess,'run',side_effect=error):
   with self.assertRaisesRegex(RuntimeError,'connection failed'):planner.cli_path()
 def test_cli_uses_repaired_env(self):
  with patch.object(planner,'cli_path',return_value='lms.exe'),patch.object(planner,'windows_cli_env',return_value={'WSL_INTEROP':'live'}),patch.object(planner.subprocess,'run',return_value=subprocess.CompletedProcess([],0,b'ok',b'')) as run:
   self.assertEqual(planner.cli('server','status'),'ok');self.assertEqual(run.call_args.kwargs['env'],{'WSL_INTEROP':'live'})
 def test_failed_cli_not_swallowed(self):
  with patch.object(planner,'cli_path',return_value='lms.exe'),patch.object(planner.subprocess,'run',return_value=subprocess.CompletedProcess([],1,b'',b'start failed')):
   with self.assertRaisesRegex(RuntimeError,'start failed'):planner.cli('server','start')
if __name__=='__main__':unittest.main()
