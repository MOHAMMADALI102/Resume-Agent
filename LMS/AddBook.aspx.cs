using System;
using System.Collections.Generic;
using System.Linq;
using System.Web;
using System.Web.UI;
using System.Web.UI.WebControls;
using System.Data.SqlClient;

namespace LMS
{
    public partial class AddBook : System.Web.UI.Page
    {
        SqlConnection conn = new SqlConnection(@"Data Source=.\SQLEXPRESS;AttachDbFilename=|DataDirectory|\book_master.mdf;Integrated Security=True;User Instance=True");
        protected void Page_Load(object sender, EventArgs e)
        {

        }

        protected void Button1_Click(object sender, EventArgs e)
        {
            Response.Redirect("Main.aspx");
        }

        protected void Button2_Click(object sender, EventArgs e)
        {
            SqlCommand cmd = new SqlCommand("Insert into Book_Master values ('" + addbook.Text + "','" + addauthor.Text + "','" + addcategory.Text + "','" + addisbm.Text + "','" + addtotal.Text + "')", conn);
            conn.Open();
            int result=cmd.ExecuteNonQuery();
            if (result > 0)
            {
                Response.Write("your book add");
            }
            else {
                Response.Write("not ADD");
            }
            conn.Close();
        }
    }
}