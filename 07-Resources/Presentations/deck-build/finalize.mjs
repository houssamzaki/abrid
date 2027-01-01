import path from 'node:path';
import {pathToFileURL} from 'node:url';
const buildDir=path.resolve(import.meta.dirname);
const presDir=path.resolve(buildDir,'..');
const skill='C:/Users/Houssam/.codex/plugins/cache/openai-primary-runtime/presentations/26.1130.10127/skills/presentations';
const runtime='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies';
const {finalizePresentation}=await import(pathToFileURL(skill+'/container_tools/artifact_tool_utils.mjs').href);
const result=await finalizePresentation({
 workspaceDir:presDir,candidatePath:path.join(buildDir,'candidate.pptx'),
 finalPath:path.join(presDir,'ABRID_Project_Journey.pptx'),
 pythonExecutable:runtime+'/python/python.exe',
 integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',
 layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],
 requestedSlideCount:15,requiredNativeTableOwnerSlides:[],requiredNativeChartOwnerSlides:[],
 fontPolicy:{basis:'design',families:['Arial']},verifyArtifactToolImport:true,
 receiptPath:path.join(buildDir,'validation.json')
});
console.log(JSON.stringify(result));
