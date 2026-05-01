import { createClient } from '@supabase/supabase-js';

const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL!;
const supabaseAnonKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!;

export const supabase = createClient(supabaseUrl, supabaseAnonKey);

export async function fetchImages() {
  try {
    // Fetch metadata from database
    const { data, error } = await supabase
      .from('detections')
      .select('*')
      .order('created_at', { ascending: false });

    if (error) {
      console.error('Database fetch error:', error);
      return [];
    }

    return data || [];
  } catch (err) {
    console.error('Fetch images error:', err);
    return [];
  }
}

export async function listStorageImages() {
  try {
    const { data, error } = await supabase
      .storage
      .from('images')
      .list();

    if (error) {
      console.error('Storage list error:', error);
      return [];
    }

    return data || [];
  } catch (err) {
    console.error('List storage error:', err);
    return [];
  }
}
