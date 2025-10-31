import { createClient } from '@supabase/supabase-js';

// Supabase configuration
const supabaseUrl = 'http://localhost:54321'; // Local Supabase URL
const supabaseKey = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const supabase = createClient(supabaseUrl, supabaseKey);

// Mock data for all students
const mockRiskTrendData = {
  "1": [
    { month: "Jan", riskScore: 65 },
    { month: "Feb", riskScore: 70 },
    { month: "Mar", riskScore: 75 },
    { month: "Apr", riskScore: 80 },
    { month: "May", riskScore: 83 },
    { month: "Jun", riskScore: 85 },
  ],
  "2": [
    { month: "Jan", riskScore: 60 },
    { month: "Feb", riskScore: 55 },
    { month: "Mar", riskScore: 50 },
    { month: "Apr", riskScore: 48 },
    { month: "May", riskScore: 46 },
    { month: "Jun", riskScore: 45 },
  ],
  "3": [
    { month: "Jan", riskScore: 15 },
    { month: "Feb", riskScore: 18 },
    { month: "Mar", riskScore: 20 },
    { month: "Apr", riskScore: 22 },
    { month: "May", riskScore: 20 },
    { month: "Jun", riskScore: 20 },
  ],
  "4": [
    { month: "Jan", riskScore: 70 },
    { month: "Feb", riskScore: 72 },
    { month: "Mar", riskScore: 75 },
    { month: "Apr", riskScore: 78 },
    { month: "May", riskScore: 80 },
    { month: "Jun", riskScore: 72 },
  ],
  "5": [
    { month: "Jan", riskScore: 45 },
    { month: "Feb", riskScore: 42 },
    { month: "Mar", riskScore: 40 },
    { month: "Apr", riskScore: 38 },
    { month: "May", riskScore: 35 },
    { month: "Jun", riskScore: 38 },
  ],
  "6": [
    { month: "Jan", riskScore: 10 },
    { month: "Feb", riskScore: 12 },
    { month: "Mar", riskScore: 15 },
    { month: "Apr", riskScore: 18 },
    { month: "May", riskScore: 15 },
    { month: "Jun", riskScore: 15 },
  ],
  "59e3e95b-e931-41a7-872e-9548d70f74f0": [
    { month: "Jan", riskScore: 15 },
    { month: "Feb", riskScore: 18 },
    { month: "Mar", riskScore: 20 },
    { month: "Apr", riskScore: 22 },
    { month: "May", riskScore: 20 },
    { month: "Jun", riskScore: 20 },
  ],
  "62f2aab3-cad0-4eee-9fa3-0a92451fe28f": [
    { month: "Jan", riskScore: 65 },
    { month: "Feb", riskScore: 70 },
    { month: "Mar", riskScore: 75 },
    { month: "Apr", riskScore: 78 },
    { month: "May", riskScore: 80 },
    { month: "Jun", riskScore: 80 },
  ],
};

const mockGradeData = {
  "1": [
    { subject: "Math", grade: 65 },
    { subject: "English", grade: 72 },
    { subject: "Science", grade: 68 },
    { subject: "History", grade: 70 },
    { subject: "PE", grade: 85 },
  ],
  "2": [
    { subject: "Math", grade: 78 },
    { subject: "English", grade: 75 },
    { subject: "Science", grade: 72 },
    { subject: "History", grade: 80 },
    { subject: "PE", grade: 88 },
  ],
  "3": [
    { subject: "Math", grade: 92 },
    { subject: "English", grade: 88 },
    { subject: "Science", grade: 90 },
    { subject: "History", grade: 85 },
    { subject: "PE", grade: 95 },
  ],
  "4": [
    { subject: "Math", grade: 60 },
    { subject: "English", grade: 65 },
    { subject: "Science", grade: 62 },
    { subject: "History", grade: 68 },
    { subject: "PE", grade: 75 },
  ],
  "5": [
    { subject: "Math", grade: 82 },
    { subject: "English", grade: 78 },
    { subject: "Science", grade: 80 },
    { subject: "History", grade: 75 },
    { subject: "PE", grade: 88 },
  ],
  "6": [
    { subject: "Math", grade: 95 },
    { subject: "English", grade: 92 },
    { subject: "Science", grade: 90 },
    { subject: "History", grade: 88 },
    { subject: "PE", grade: 98 },
  ],
  "59e3e95b-e931-41a7-872e-9548d70f74f0": [
    { subject: "Math", grade: 45 },
    { subject: "English", grade: 38 },
    { subject: "Science", grade: 42 },
    { subject: "History", grade: 35 },
    { subject: "PE", grade: 60 },
  ],
  "62f2aab3-cad0-4eee-9fa3-0a92451fe28f": [
    { subject: "Math", grade: 55 },
    { subject: "English", grade: 30 },
    { subject: "Science", grade: 60 },
    { subject: "History", grade: 23 },
    { subject: "PE", grade: 45 },
  ],
};

async function populateRiskHistory() {
  console.log('🔄 Populating risk history data...');
  
  for (const [studentId, riskData] of Object.entries(mockRiskTrendData)) {
    const riskHistoryRecords = riskData.map((entry, index) => ({
      student_id: studentId,
      risk_score: entry.riskScore,
      calculated_at: new Date(2025, index, 1).toISOString(), // Jan-Jun 2025
    }));

    const { error } = await supabase
      .from('student_risk_history')
      .insert(riskHistoryRecords);

    if (error) {
      console.error(`❌ Error inserting risk history for student ${studentId}:`, error);
    } else {
      console.log(`✅ Inserted ${riskHistoryRecords.length} risk history records for student ${studentId}`);
    }
  }
}

async function populateSubjectGrades() {
  console.log('🔄 Populating subject grades data...');
  
  for (const [studentId, gradeData] of Object.entries(mockGradeData)) {
    const subjectGradeRecords = gradeData.map(entry => ({
      student_id: studentId,
      subject: entry.subject,
      grade: entry.grade,
    }));

    const { error } = await supabase
      .from('student_subject_grades')
      .insert(subjectGradeRecords);

    if (error) {
      console.error(`❌ Error inserting subject grades for student ${studentId}:`, error);
    } else {
      console.log(`✅ Inserted ${subjectGradeRecords.length} subject grade records for student ${studentId}`);
    }
  }
}

async function main() {
  try {
    console.log('🚀 Starting database population...');
    
    await populateRiskHistory();
    await populateSubjectGrades();
    
    console.log('🎉 Database population completed successfully!');
    console.log('📊 Charts should now display data for all students.');
    
  } catch (error) {
    console.error('💥 Error during database population:', error);
  }
}

main();
